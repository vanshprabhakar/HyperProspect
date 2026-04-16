#!/usr/bin/env python3
"""
REST API Server for Compliance & Client Monitoring
Integrates client_monitor and compliance_updater
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime
from functools import wraps
import time
from dataclasses import asdict

from client_monitor import ClientMonitor
from compliance_updater import ComplianceUpdater

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend integration

# Cache storage
_cache = {}
_cache_timeout = 300  # 5 minutes


def cache_response(timeout=300):
    """Cache decorator for API responses"""
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            cache_key = f.__name__ + str(request.args)

            if cache_key in _cache:
                cached_data, timestamp = _cache[cache_key]
                if time.time() - timestamp < timeout:
                    return cached_data

            result = f(*args, **kwargs)
            _cache[cache_key] = (result, time.time())
            return result
        return wrapper
    return decorator


def timed_response(f):
    """Add response time to API responses"""
    @wraps(f)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = f(*args, **kwargs)
        duration = round((time.time() - start) * 1000, 2)  # ms

        if isinstance(result, tuple):
            data, status = result
            if isinstance(data, dict) and 'data' in data:
                data['meta'] = data.get('meta', {})
                data['meta']['response_time_ms'] = duration
            return data, status

        return result
    return wrapper


@app.route('/')
def index():
    """API root - health check and info"""
    return jsonify({
        "name": "Compliance & Client Monitoring API",
        "version": "1.0.0",
        "status": "healthy",
        "endpoints": [
            "GET /clients",
            "GET /clients/<client_name>",
            "GET /compliance-updates",
            "GET /client-impact",
            "GET /recommendations",
            "GET /health"
        ]
    })


@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "services": {
            "client_monitor": "operational",
            "compliance_updater": "operational"
        }
    })


@app.route('/clients')
@timed_response
@cache_response(timeout=300)
def get_clients():
    """
    GET /clients
    Returns list of all clients with their current status

    Query params:
    - industry: filter by industry (e.g., fintech, insurance)
    - volume: filter by volume (low, medium, high)
    - min_mrr: minimum MRR threshold
    """
    try:
        # Initialize monitor
        monitor = ClientMonitor()
        monitor.load_clients()
        monitor.load_compliance_rules()

        # Get query params
        industry = request.args.get('industry')
        volume = request.args.get('volume')
        min_mrr = request.args.get('min_mrr', type=float)

        # Filter clients
        clients = monitor.clients
        if industry:
            clients = [c for c in clients if c.industry == industry]
        if volume:
            clients = [c for c in clients if c.volume == volume]
        if min_mrr:
            clients = [c for c in clients if c.mrr >= min_mrr]

        # Get compliance impact for each client
        compliance_impact = monitor.detect_compliance_impact()
        impact_by_client = {}
        for impact in compliance_impact:
            client_name = impact['client']
            if client_name not in impact_by_client:
                impact_by_client[client_name] = []
            impact_by_client[client_name].append(impact)

        # Build response
        clients_data = []
        for client in clients:
            client_dict = asdict(client)
            client_dict['compliance_issues'] = len(impact_by_client.get(client.name, []))
            client_dict['at_risk'] = client_dict['compliance_issues'] > 0
            clients_data.append(client_dict)

        return jsonify({
            "success": True,
            "data": {
                "clients": clients_data,
                "total": len(clients_data),
                "filters_applied": {
                    "industry": industry,
                    "volume": volume,
                    "min_mrr": min_mrr
                }
            },
            "meta": {
                "timestamp": datetime.now().isoformat()
            }
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/clients/<client_name>')
@timed_response
@cache_response(timeout=300)
def get_client_detail(client_name):
    """
    GET /clients/<client_name>
    Returns detailed information about a specific client
    """
    try:
        monitor = ClientMonitor()
        monitor.load_clients()
        monitor.load_compliance_rules()

        # Find client
        client = next((c for c in monitor.clients if c.name == client_name), None)
        if not client:
            return jsonify({
                "success": False,
                "error": "Client not found"
            }), 404

        # Get compliance impact
        compliance_impact = monitor.detect_compliance_impact()
        client_impacts = [i for i in compliance_impact if i['client'] == client_name]

        # Get recommendations
        recommendations = monitor.generate_upsell_recommendations()
        client_recs = [asdict(r) for r in recommendations if r.client == client_name]

        # Calculate potential MRR increase
        potential_mrr = sum(
            int(rec['estimated_mrr_increase'].replace('$', '').replace(',', ''))
            for rec in client_recs
        )

        return jsonify({
            "success": True,
            "data": {
                "client": asdict(client),
                "compliance_impact": {
                    "total_issues": len(client_impacts),
                    "issues": client_impacts
                },
                "recommendations": {
                    "total": len(client_recs),
                    "items": client_recs,
                    "potential_mrr_increase": f"${potential_mrr:,}"
                }
            },
            "meta": {
                "timestamp": datetime.now().isoformat()
            }
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/compliance-updates')
@timed_response
@cache_response(timeout=180)
def get_compliance_updates():
    """
    GET /compliance-updates
    Returns recent compliance rule changes

    Query params:
    - industry: filter by industry
    - type: filter by change type (new, updated, removed)
    - severity: filter by severity (critical, high, medium, low)
    """
    try:
        # Initialize updater
        updater = ComplianceUpdater()
        changes = updater.run_update_cycle()

        # Get query params
        industry = request.args.get('industry')
        change_type = request.args.get('type')
        severity = request.args.get('severity')

        # Filter changes
        filtered_changes = changes
        if industry:
            filtered_changes = [c for c in filtered_changes if c.industry == industry]
        if change_type:
            filtered_changes = [c for c in filtered_changes if c.type == change_type]
        if severity:
            filtered_changes = [c for c in filtered_changes if c.severity == severity]

        # Convert to dict
        changes_data = [asdict(c) for c in filtered_changes]

        # Generate summary
        summary = {
            "total_changes": len(changes_data),
            "new_rules": len([c for c in changes if c.type == "new"]),
            "updated_rules": len([c for c in changes if c.type == "updated"]),
            "removed_rules": len([c for c in changes if c.type == "removed"]),
            "critical_changes": len([c for c in changes if c.severity == "critical"]),
            "by_industry": {}
        }

        # Count by industry
        for change in changes:
            industry_name = change.industry
            summary["by_industry"][industry_name] = summary["by_industry"].get(industry_name, 0) + 1

        return jsonify({
            "success": True,
            "data": {
                "changes": changes_data,
                "summary": summary,
                "filters_applied": {
                    "industry": industry,
                    "type": change_type,
                    "severity": severity
                }
            },
            "meta": {
                "timestamp": datetime.now().isoformat(),
                "cache_expires": 180
            }
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/client-impact')
@timed_response
@cache_response(timeout=300)
def get_client_impact():
    """
    GET /client-impact
    Returns integrated analysis of compliance changes and client impact

    This is the main endpoint that combines both systems
    """
    try:
        # Initialize both systems
        updater = ComplianceUpdater()
        compliance_changes = updater.run_update_cycle()

        monitor = ClientMonitor()
        monitor.load_clients()
        monitor.load_compliance_rules()

        # Get compliance impact
        compliance_impact = monitor.detect_compliance_impact()

        # Get recommendations
        recommendations = monitor.generate_upsell_recommendations()

        # Calculate metrics
        total_potential_mrr = sum(
            int(rec.estimated_mrr_increase.replace('$', '').replace(',', ''))
            for rec in recommendations
        )

        # Build impact summary by client
        client_impact_summary = {}
        for impact in compliance_impact:
            client_name = impact['client']
            if client_name not in client_impact_summary:
                client_impact_summary[client_name] = {
                    "client": client_name,
                    "compliance_issues": 0,
                    "missing_services": set(),
                    "recommendations": [],
                    "potential_mrr_increase": 0
                }

            client_impact_summary[client_name]["compliance_issues"] += 1
            client_impact_summary[client_name]["missing_services"].update(impact['missing_services'])

        # Add recommendations to summary
        for rec in recommendations:
            if rec.client in client_impact_summary:
                client_impact_summary[rec.client]["recommendations"].append({
                    "recommendation": rec.recommendation,
                    "priority": rec.priority,
                    "mrr_increase": rec.estimated_mrr_increase
                })

                mrr_value = int(rec.estimated_mrr_increase.replace('$', '').replace(',', ''))
                client_impact_summary[rec.client]["potential_mrr_increase"] += mrr_value

        # Convert sets to lists for JSON serialization
        for client_data in client_impact_summary.values():
            client_data["missing_services"] = list(client_data["missing_services"])
            client_data["potential_mrr_increase"] = f"${client_data['potential_mrr_increase']:,}"

        # Sort by number of issues (descending)
        sorted_clients = sorted(
            client_impact_summary.values(),
            key=lambda x: x['compliance_issues'],
            reverse=True
        )

        # Build response
        return jsonify({
            "success": True,
            "data": {
                "overview": {
                    "total_clients": len(monitor.clients),
                    "impacted_clients": len(client_impact_summary),
                    "compliance_changes": len(compliance_changes),
                    "total_recommendations": len(recommendations),
                    "potential_mrr_increase": f"${total_potential_mrr:,}"
                },
                "compliance_updates": {
                    "new_rules": len([c for c in compliance_changes if c.type == "new"]),
                    "updated_rules": len([c for c in compliance_changes if c.type == "updated"]),
                    "critical_changes": len([c for c in compliance_changes if c.severity == "critical"]),
                    "recent_changes": [
                        {
                            "change": c.change,
                            "industry": c.industry,
                            "impact": c.impact,
                            "severity": c.severity,
                            "effective_date": c.effective_date
                        }
                        for c in compliance_changes[:5]  # Top 5
                    ]
                },
                "client_impact": sorted_clients,
                "high_priority_actions": [
                    {
                        "client": rec.client,
                        "recommendation": rec.recommendation,
                        "impact": rec.impact,
                        "priority": rec.priority,
                        "mrr_increase": rec.estimated_mrr_increase
                    }
                    for rec in recommendations
                    if rec.priority in ["critical", "high"]
                ][:10]  # Top 10
            },
            "meta": {
                "timestamp": datetime.now().isoformat(),
                "generated_by": "integrated_analysis"
            }
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/recommendations')
@timed_response
@cache_response(timeout=300)
def get_recommendations():
    """
    GET /recommendations
    Returns upsell recommendations for all clients

    Query params:
    - client: filter by client name
    - priority: filter by priority (critical, high, medium, low)
    - min_mrr: minimum MRR increase threshold
    """
    try:
        monitor = ClientMonitor()
        monitor.load_clients()
        monitor.load_compliance_rules()

        recommendations = monitor.generate_upsell_recommendations()

        # Get query params
        client = request.args.get('client')
        priority = request.args.get('priority')
        min_mrr = request.args.get('min_mrr', type=int)

        # Filter recommendations
        filtered_recs = recommendations
        if client:
            filtered_recs = [r for r in filtered_recs if r.client == client]
        if priority:
            filtered_recs = [r for r in filtered_recs if r.priority == priority]
        if min_mrr:
            filtered_recs = [
                r for r in filtered_recs
                if int(r.estimated_mrr_increase.replace('$', '').replace(',', '')) >= min_mrr
            ]

        # Convert to dict
        recs_data = [asdict(r) for r in filtered_recs]

        # Calculate totals
        total_mrr = sum(
            int(r['estimated_mrr_increase'].replace('$', '').replace(',', ''))
            for r in recs_data
        )

        # Group by priority
        by_priority = {}
        for rec in filtered_recs:
            by_priority[rec.priority] = by_priority.get(rec.priority, 0) + 1

        return jsonify({
            "success": True,
            "data": {
                "recommendations": recs_data,
                "summary": {
                    "total": len(recs_data),
                    "total_mrr_impact": f"${total_mrr:,}",
                    "by_priority": by_priority
                },
                "filters_applied": {
                    "client": client,
                    "priority": priority,
                    "min_mrr": min_mrr
                }
            },
            "meta": {
                "timestamp": datetime.now().isoformat()
            }
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/stats')
@timed_response
def get_stats():
    """
    GET /stats
    Returns overall system statistics
    """
    try:
        monitor = ClientMonitor()
        monitor.load_clients()
        monitor.load_compliance_rules()

        updater = ComplianceUpdater()
        updater.load_previous_state()

        compliance_impact = monitor.detect_compliance_impact()
        recommendations = monitor.generate_upsell_recommendations()

        total_mrr = sum(
            int(rec.estimated_mrr_increase.replace('$', '').replace(',', ''))
            for rec in recommendations
        )

        return jsonify({
            "success": True,
            "data": {
                "clients": {
                    "total": len(monitor.clients),
                    "at_risk": len(set(i['client'] for i in compliance_impact)),
                    "by_industry": {
                        industry: len([c for c in monitor.clients if c.industry == industry])
                        for industry in set(c.industry for c in monitor.clients)
                    }
                },
                "compliance": {
                    "total_rules": len(updater.previous_rules),
                    "compliance_issues": len(compliance_impact)
                },
                "recommendations": {
                    "total": len(recommendations),
                    "potential_mrr": f"${total_mrr:,}",
                    "by_priority": {
                        priority: len([r for r in recommendations if r.priority == priority])
                        for priority in ["critical", "high", "medium", "low"]
                    }
                }
            },
            "meta": {
                "timestamp": datetime.now().isoformat()
            }
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        "success": False,
        "error": "Endpoint not found",
        "available_endpoints": [
            "/clients",
            "/clients/<client_name>",
            "/compliance-updates",
            "/client-impact",
            "/recommendations",
            "/stats",
            "/health"
        ]
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({
        "success": False,
        "error": "Internal server error"
    }), 500


if __name__ == '__main__':
    print("="*80)
    print("🚀 Starting Compliance & Client Monitoring API Server")
    print("="*80)
    print("\nEndpoints:")
    print("  • GET  /                    - API info")
    print("  • GET  /health              - Health check")
    print("  • GET  /clients             - List all clients")
    print("  • GET  /clients/<name>      - Client details")
    print("  • GET  /compliance-updates  - Compliance changes")
    print("  • GET  /client-impact       - Integrated analysis")
    print("  • GET  /recommendations     - Upsell recommendations")
    print("  • GET  /stats               - System statistics")
    print("\n" + "="*80)
    print("Server running at: http://localhost:5000")
    print("="*80 + "\n")

    app.run(host='0.0.0.0', port=5000, debug=True)
