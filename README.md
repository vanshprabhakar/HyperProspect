# Sales Intelligence Platform

A modern React-based sales intelligence platform for tracking prospects, monitoring buying signals, and managing client relationships.

## Features

- **Dashboard**: Overview of key metrics and recent activity
- **Prospect Search**: Search and filter companies with advanced criteria
- **Prospect Profile**: Detailed company information with signals and contacts
- **Alerts & Signals**: Real-time notifications for funding, hiring, and news events
- **Client Intelligence**: Monitor existing client health and engagement

## Tech Stack

- **React 18** - UI framework
- **Vite** - Build tool and dev server
- **Tailwind CSS** - Styling
- **React Router** - Navigation
- **Axios** - API calls
- **Lucide React** - Icons

## Getting Started

### Prerequisites

- Node.js 18+ and npm

### Installation

1. Clone the repository
2. Install dependencies:

```bash
npm install
```

3. Create environment file:

```bash
cp .env.example .env
```

4. Update `.env` with your API URL

### Development

Start the development server:

```bash
npm run dev
```

The application will open at `http://localhost:3000`

### Build

Build for production:

```bash
npm run build
```

Preview production build:

```bash
npm run preview
```

## Project Structure

```
src/
├── components/         # Reusable UI components
│   ├── Sidebar.jsx
│   ├── Layout.jsx
│   ├── Header.jsx
│   ├── SearchBar.jsx
│   ├── SectionCard.jsx
│   ├── SignalCard.jsx
│   ├── ScoreBadge.jsx
│   ├── EmailEditor.jsx
│   ├── ClientImpactCard.jsx
│   ├── LoadingSpinner.jsx
│   └── ErrorMessage.jsx
├── pages/             # Page components
│   ├── Dashboard.jsx
│   ├── ProspectSearch.jsx
│   ├── ProspectProfile.jsx
│   ├── Alerts.jsx
│   └── ClientIntelligence.jsx
├── utils/             # Utility functions
│   └── api.js
├── hooks/             # Custom React hooks
│   └── useApi.js
├── App.jsx           # Main app component
├── main.jsx          # Entry point
└── index.css         # Global styles
```

## Components

### Core Components

- **SearchBar**: Search input with filter button
- **SectionCard**: Card container with title and optional action
- **SignalCard**: Display buying signals (funding, hiring, news)
- **ScoreBadge**: Color-coded score badge
- **EmailEditor**: Modal for composing emails with AI generation
- **ClientImpactCard**: Client health and engagement card
- **LoadingSpinner**: Loading state indicator
- **ErrorMessage**: Error display with dismiss option

### Layout Components

- **Sidebar**: Navigation sidebar with user info
- **Layout**: Main layout wrapper
- **Header**: Page header with title and actions

## API Integration

The application uses Axios for API calls. Configure the base URL in `.env`:

```
VITE_API_URL=http://localhost:8000/api
```

API utilities are organized in `src/utils/api.js`:

- `prospectAPI`: Prospect search and management
- `signalsAPI`: Buying signals and alerts
- `clientsAPI`: Client intelligence and health
- `emailAPI`: Email composition and sending
- `dashboardAPI`: Dashboard statistics

## Customization

### Colors

Update theme colors in `tailwind.config.js`:

```js
theme: {
  extend: {
    colors: {
      primary: { ... },
      dark: { ... }
    }
  }
}
```

### API Endpoints

Modify API endpoints in `src/utils/api.js`

## License

MIT
