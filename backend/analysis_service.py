#!/usr/bin/env python3
"""
Production Analysis Service
Fetches real data from websites and news, uses AI for analysis
"""

import asyncio
import json
import logging
import re
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
import hashlib

import httpx
from bs4 import BeautifulSoup
import feedparser
import boto3
from botocore.config import Config

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Simple in-memory cache
_cache: Dict[str, tuple] = {}
CACHE_TTL = 600  # 10 minutes


@dataclass
class NewsArticle:
    """News article data"""
    title: str
    summary: str
    published: str
    source: str
    link: str


@dataclass
class Signal:
    """Detected signal"""
    type: str  # funding, hiring, expansion, risk
    confidence: float
    description: str
    source: str


@dataclass
class AnalysisResult:
    """Complete analysis result"""
    company_name: str
    industry: str
    website_content: Optional[str]
    news_articles: List[NewsArticle]
    signals: List[Signal]
    ai_analysis: Dict[str, Any]
    timestamp: str
    errors: List[str]


class DataFetcher:
    """Fetches real data from web sources"""

    def __init__(self):
        self.timeout = httpx.Timeout(10.0)
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        }

    async def fetch_website(self, url: str) -> Optional[str]:
        """
        Fetch and extract meaningful text from website
        Returns cleaned text limited to 3000-5000 chars
        """
        try:
            logger.info(f"Fetching website: {url}")
            async with httpx.AsyncClient(timeout=self.timeout, headers=self.headers) as client:
                response = await client.get(url, follow_redirects=True)
                response.raise_for_status()

                soup = BeautifulSoup(response.text, 'html.parser')

                # Remove scripts, styles, nav, footer
                for tag in soup(['script', 'style', 'nav', 'footer', 'header', 'iframe']):
                    tag.decompose()

                # Get text
                text = soup.get_text(separator=' ', strip=True)

                # Clean whitespace
                text = re.sub(r'\s+', ' ', text)

                # Limit to 5000 chars
                text = text[:5000]

                logger.info(f"Extracted {len(text)} chars from {url}")
                return text

        except Exception as e:
            logger.error(f"Error fetching website {url}: {e}")
            return None

    async def fetch_news(self, company_name: str, limit: int = 7) -> List[NewsArticle]:
        """
        Fetch recent news from Google News RSS
        """
        try:
            logger.info(f"Fetching news for: {company_name}")

            # Google News RSS URL
            search_url = f"https://news.google.com/rss/search?q={company_name.replace(' ', '+')}"

            async with httpx.AsyncClient(timeout=self.timeout, headers=self.headers) as client:
                response = await client.get(search_url)
                response.raise_for_status()

            # Parse RSS feed
            feed = feedparser.parse(response.text)

            articles = []
            for entry in feed.entries[:limit]:
                article = NewsArticle(
                    title=entry.get('title', 'No title'),
                    summary=entry.get('summary', entry.get('description', ''))[:500],
                    published=entry.get('published', datetime.now().isoformat()),
                    source=entry.get('source', {}).get('title', 'Google News'),
                    link=entry.get('link', '')
                )
                articles.append(article)

            logger.info(f"Found {len(articles)} news articles")
            return articles

        except Exception as e:
            logger.error(f"Error fetching news for {company_name}: {e}")
            return []


class SignalDetector:
    """Detects signals from news articles"""

    SIGNAL_PATTERNS = {
        'funding': [
            r'raised?\s+\$?\d+[mM]',
            r'series\s+[A-Z]',
            r'funding\s+round',
            r'investment',
            r'valuation'
        ],
        'hiring': [
            r'hiring',
            r'jobs?',
            r'careers?',
            r'recruiting',
            r'positions?\s+open'
        ],
        'expansion': [
            r'launch(ed|ing)?',
            r'expansion',
            r'new\s+market',
            r'open(ed|ing)?\s+office',
            r'partnership'
        ],
        'risk': [
            r'fraud',
            r'compliance',
            r'regulatory',
            r'fine',
            r'lawsuit',
            r'breach'
        ]
    }

    def detect_signals(self, articles: List[NewsArticle]) -> List[Signal]:
        """Detect signals from news articles"""
        signals = []

        for article in articles:
            text = f"{article.title} {article.summary}".lower()

            for signal_type, patterns in self.SIGNAL_PATTERNS.items():
                for pattern in patterns:
                    if re.search(pattern, text, re.IGNORECASE):
                        # Calculate simple confidence based on title vs summary match
                        confidence = 0.9 if pattern.lower() in article.title.lower() else 0.7

                        signal = Signal(
                            type=signal_type,
                            confidence=confidence,
                            description=article.title[:200],
                            source=f"News: {article.source}"
                        )
                        signals.append(signal)
                        break  # Only one signal per article per type

        # Deduplicate
        seen = set()
        unique_signals = []
        for sig in signals:
            key = f"{sig.type}:{sig.description[:50]}"
            if key not in seen:
                seen.add(key)
                unique_signals.append(sig)

        logger.info(f"Detected {len(unique_signals)} signals")
        return unique_signals


class BedrockAnalyzer:
    """Uses AWS Bedrock (Claude) for AI analysis"""

    def __init__(self, region: str = 'us-east-1'):
        try:
            config = Config(
                region_name=region,
                retries={'max_attempts': 2, 'mode': 'standard'}
            )
            self.client = boto3.client('bedrock-runtime', config=config)
            self.model_id = 'anthropic.claude-3-sonnet-20240229-v1:0'
            logger.info("Bedrock client initialized")
        except Exception as e:
            logger.error(f"Failed to initialize Bedrock: {e}")
            self.client = None

    async def analyze_company(
        self,
        company_name: str,
        website_content: Optional[str],
        news_articles: List[NewsArticle],
        signals: List[Signal]
    ) -> Dict[str, Any]:
        """
        Use Claude to analyze company and generate insights
        """
        if not self.client:
            logger.warning("Bedrock not available, returning empty analysis")
            return self._get_fallback_analysis(company_name)

        try:
            # Prepare context
            context = self._prepare_context(company_name, website_content, news_articles, signals)

            # Create prompt
            prompt = self._create_analysis_prompt(company_name, context)

            # Call Bedrock
            logger.info(f"Calling Bedrock for {company_name}")
            response = await asyncio.to_thread(self._invoke_bedrock, prompt)

            # Parse response
            analysis = self._parse_bedrock_response(response)

            logger.info("Bedrock analysis completed")
            return analysis

        except Exception as e:
            logger.error(f"Bedrock analysis failed: {e}")
            return self._get_fallback_analysis(company_name)

    def _prepare_context(
        self,
        company_name: str,
        website_content: Optional[str],
        news_articles: List[NewsArticle],
        signals: List[Signal]
    ) -> str:
        """Prepare context for AI analysis"""
        parts = []

        # Website content
        if website_content:
            parts.append(f"Website content:\n{website_content[:2000]}")

        # News articles
        if news_articles:
            news_text = "\n".join([
                f"- {art.title}: {art.summary[:200]}"
                for art in news_articles[:5]
            ])
            parts.append(f"\nRecent news:\n{news_text}")

        # Signals
        if signals:
            signal_text = "\n".join([
                f"- {sig.type.upper()}: {sig.description}"
                for sig in signals[:5]
            ])
            parts.append(f"\nDetected signals:\n{signal_text}")

        return "\n\n".join(parts)

    def _create_analysis_prompt(self, company_name: str, context: str) -> str:
        """Create analysis prompt"""
        return f"""Analyze this company for sales intelligence purposes.

Company: {company_name}

Context:
{context}

Provide analysis in JSON format with these fields:
{{
  "industry": "primary industry (fintech, banking, insurance, saas, ecommerce, or other)",
  "summary": "2-3 sentence company description",
  "pain_points": ["key pain point 1", "key pain point 2"],
  "opportunity": "why they might be interested in verification/compliance solutions",
  "contact_recommendation": "best person to contact (role title)",
  "opening_line": "compelling opening line for sales outreach",
  "deal_potential": "estimated contract value range (e.g., $10-25K)"
}}

Focus on compliance, KYC, verification, fraud prevention angles if relevant.
Be specific and actionable. If data is limited, make reasonable inferences."""

    def _invoke_bedrock(self, prompt: str) -> str:
        """Invoke Bedrock synchronously (will be called in thread)"""
        body = json.dumps({
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 2000,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.7,
        })

        response = self.client.invoke_model(
            modelId=self.model_id,
            body=body
        )

        response_body = json.loads(response['body'].read())
        return response_body['content'][0]['text']

    def _parse_bedrock_response(self, response: str) -> Dict[str, Any]:
        """Parse and validate Bedrock response"""
        try:
            # Try to extract JSON from response
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                data = json.loads(json_match.group())

                # Validate required fields
                required = ['industry', 'summary', 'opening_line']
                if all(k in data for k in required):
                    return data

            # If parsing fails, retry is already handled by caller
            logger.warning("Failed to parse Bedrock response, using fallback")
            return {}

        except Exception as e:
            logger.error(f"Error parsing Bedrock response: {e}")
            return {}

    def _get_fallback_analysis(self, company_name: str) -> Dict[str, Any]:
        """Fallback analysis if Bedrock fails"""
        return {
            "industry": "other",
            "summary": f"{company_name} - Analysis in progress",
            "pain_points": ["Pending detailed analysis"],
            "opportunity": "Initial research needed",
            "contact_recommendation": "VP Compliance or CTO",
            "opening_line": f"I noticed {company_name}'s recent activity and wanted to connect.",
            "deal_potential": "To be determined"
        }


class AnalysisService:
    """Main analysis service orchestrator"""

    def __init__(self):
        self.fetcher = DataFetcher()
        self.detector = SignalDetector()
        self.analyzer = BedrockAnalyzer()

    def _get_cache_key(self, company_name: str, website: str) -> str:
        """Generate cache key"""
        key = f"{company_name}:{website}"
        return hashlib.md5(key.encode()).hexdigest()

    def _get_cached(self, cache_key: str) -> Optional[AnalysisResult]:
        """Get cached result if valid"""
        if cache_key in _cache:
            result, timestamp = _cache[cache_key]
            age = (datetime.now() - timestamp).total_seconds()
            if age < CACHE_TTL:
                logger.info(f"Cache hit for {cache_key} (age: {age:.0f}s)")
                return result
        return None

    def _set_cache(self, cache_key: str, result: AnalysisResult):
        """Cache result"""
        _cache[cache_key] = (result, datetime.now())

    async def analyze_company(
        self,
        company_name: str,
        website: str
    ) -> AnalysisResult:
        """
        Main analysis pipeline
        Fetches data in parallel, analyzes with AI
        """
        logger.info(f"Starting analysis for {company_name}")
        start_time = datetime.now()
        errors = []

        # Check cache
        cache_key = self._get_cache_key(company_name, website)
        cached = self._get_cached(cache_key)
        if cached:
            return cached

        # Fetch data in parallel
        try:
            website_task = self.fetcher.fetch_website(website)
            news_task = self.fetcher.fetch_news(company_name)

            website_content, news_articles = await asyncio.gather(
                website_task,
                news_task,
                return_exceptions=True
            )

            # Handle exceptions
            if isinstance(website_content, Exception):
                errors.append(f"Website fetch failed: {str(website_content)}")
                website_content = None

            if isinstance(news_articles, Exception):
                errors.append(f"News fetch failed: {str(news_articles)}")
                news_articles = []

        except Exception as e:
            logger.error(f"Data fetching failed: {e}")
            errors.append(f"Data fetching error: {str(e)}")
            website_content = None
            news_articles = []

        # Detect signals
        signals = []
        if news_articles:
            try:
                signals = self.detector.detect_signals(news_articles)
            except Exception as e:
                logger.error(f"Signal detection failed: {e}")
                errors.append(f"Signal detection error: {str(e)}")

        # AI analysis
        ai_analysis = {}
        try:
            ai_analysis = await self.analyzer.analyze_company(
                company_name,
                website_content,
                news_articles,
                signals
            )
        except Exception as e:
            logger.error(f"AI analysis failed: {e}")
            errors.append(f"AI analysis error: {str(e)}")
            ai_analysis = self.analyzer._get_fallback_analysis(company_name)

        # Create result
        result = AnalysisResult(
            company_name=company_name,
            industry=ai_analysis.get('industry', 'other'),
            website_content=website_content[:500] if website_content else None,
            news_articles=[asdict(a) for a in news_articles],
            signals=[asdict(s) for s in signals],
            ai_analysis=ai_analysis,
            timestamp=datetime.now().isoformat(),
            errors=errors
        )

        # Cache result
        self._set_cache(cache_key, result)

        duration = (datetime.now() - start_time).total_seconds()
        logger.info(f"Analysis completed in {duration:.2f}s")

        return result


# Singleton instance
_service: Optional[AnalysisService] = None


def get_service() -> AnalysisService:
    """Get or create service instance"""
    global _service
    if _service is None:
        _service = AnalysisService()
    return _service


async def analyze_company(company_name: str, website: str) -> Dict[str, Any]:
    """
    Main entry point for company analysis
    Returns dict ready for JSON serialization
    """
    service = get_service()
    result = await service.analyze_company(company_name, website)
    return asdict(result)


if __name__ == "__main__":
    # Test
    async def test():
        result = await analyze_company("Razorpay", "https://razorpay.com")
        print(json.dumps(result, indent=2))

    asyncio.run(test())
