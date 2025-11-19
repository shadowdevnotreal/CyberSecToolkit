#!/usr/bin/env python3
"""
CyberSecToolKit - Enhanced Interactive Reporting Engine
Professional-grade security assessment reports with interactive visualizations

Features:
- Interactive Plotly visualizations
- AI-powered executive summaries
- Multi-format export (HTML, JSON, PDF-ready)
- Security findings dashboard
- Timeline analysis
- Cyberpunk-themed professional design
"""

import os
import sys
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Any
import pandas as pd

# Add scripts to path
sys.path.insert(0, os.path.dirname(__file__))
from logging_utils import setup_logger
from config import config

# Setup logging
logger = setup_logger(__name__, 'enhanced_reporting.log')

# Try to import optional dependencies
try:
    import plotly.graph_objects as go
    from plotly.subplots import make_subplots
    import plotly.express as px
    HAS_PLOTLY = True
    logger.info("Plotly available for interactive visualizations")
except ImportError:
    HAS_PLOTLY = False
    logger.warning("Plotly not available - install with: pip install plotly")

try:
    from visualization_engine import VisualizationEngine
    HAS_VIZ_ENGINE = True
    logger.info("Visualization engine available")
except ImportError:
    HAS_VIZ_ENGINE = False
    logger.warning("Visualization engine not available")

try:
    from ai_assistant import CyberHawkAssistant
    HAS_AI = True
    logger.info("Cyber Hawk AI assistant available")
except ImportError:
    HAS_AI = False
    logger.warning("AI assistant not available")


class EnhancedReportGenerator:
    """
    Enhanced report generator with interactive visualizations and AI insights.

    This class aggregates security assessment data from multiple sources
    and generates professional interactive reports suitable for presenting
    to stakeholders, management, and technical teams.

    Attributes:
        log_dir (Path): Directory containing log files and scan results
        report_dir (Path): Output directory for generated reports
        viz_engine: Visualization engine instance (if available)
        ai_assistant: AI assistant instance (if available)
    """

    def __init__(self, log_dir: str = "./logs", report_dir: str = "./logs/reports"):
        """
        Initialize the enhanced report generator.

        Args:
            log_dir: Path to logs directory
            report_dir: Path to reports output directory
        """
        self.log_dir = Path(log_dir)
        self.report_dir = Path(report_dir)
        self.report_dir.mkdir(parents=True, exist_ok=True)

        logger.info(f"Enhanced Report Generator initialized")
        logger.info(f"Log directory: {self.log_dir}")
        logger.info(f"Report directory: {self.report_dir}")

        # Initialize visualization engine if available
        self.viz_engine = VisualizationEngine() if HAS_VIZ_ENGINE else None

        # Initialize AI assistant if available
        self.ai_assistant = None
        if HAS_AI:
            try:
                groq_api_key = config.get('groq', {}).get('api_key')
                if groq_api_key:
                    self.ai_assistant = CyberHawkAssistant(api_key=groq_api_key)
                    logger.info("AI assistant initialized for report insights")
            except Exception as e:
                logger.warning(f"Could not initialize AI assistant: {e}")

    def aggregate_scan_data(self) -> Dict[str, Any]:
        """
        Aggregate data from all security scans and tests.

        Returns:
            Dictionary containing aggregated scan data
        """
        logger.info("Aggregating scan data from all sources")

        data = {
            'reconnaissance': self._load_reconnaissance_data(),
            'vulnerabilities': self._load_vulnerability_data(),
            'anomalies': self._load_anomaly_data(),
            'threats': self._load_threat_data(),
            'password_analysis': self._load_password_data(),
            'packet_analysis': self._load_packet_data(),
            'system_logs': self._load_system_logs(),
            'timestamp': datetime.now().isoformat()
        }

        logger.info(f"Aggregated {len(data)} data categories")
        return data

    def _load_reconnaissance_data(self) -> Dict[str, Any]:
        """Load reconnaissance scan results."""
        recon_log = self.log_dir / "reconnaissance_results.log"
        if recon_log.exists():
            try:
                with open(recon_log, 'r') as f:
                    content = f.read()
                    return {
                        'available': True,
                        'content': content,
                        'lines': len(content.split('\n'))
                    }
            except Exception as e:
                logger.error(f"Error loading reconnaissance data: {e}")
        return {'available': False}

    def _load_vulnerability_data(self) -> Dict[str, Any]:
        """Load vulnerability scan results."""
        vuln_log = self.log_dir / "vulnerability_scan_results.log"
        if vuln_log.exists():
            try:
                with open(vuln_log, 'r') as f:
                    content = f.read()
                    # Parse for severity indicators
                    critical = content.lower().count('critical')
                    high = content.lower().count('high')
                    medium = content.lower().count('medium')
                    low = content.lower().count('low')

                    return {
                        'available': True,
                        'content': content,
                        'severity_counts': {
                            'critical': critical,
                            'high': high,
                            'medium': medium,
                            'low': low
                        },
                        'total_findings': critical + high + medium + low
                    }
            except Exception as e:
                logger.error(f"Error loading vulnerability data: {e}")
        return {'available': False, 'severity_counts': {}, 'total_findings': 0}

    def _load_anomaly_data(self) -> Dict[str, Any]:
        """Load anomaly detection results."""
        anomaly_file = self.log_dir / "anomaly_results.json"
        if anomaly_file.exists():
            try:
                with open(anomaly_file, 'r') as f:
                    data = json.load(f)
                    predictions = data.get('predictions', [])
                    anomaly_count = predictions.count(-1)
                    normal_count = predictions.count(1)

                    return {
                        'available': True,
                        'data': data,
                        'anomaly_count': anomaly_count,
                        'normal_count': normal_count,
                        'total_analyzed': len(predictions)
                    }
            except Exception as e:
                logger.error(f"Error loading anomaly data: {e}")
        return {'available': False}

    def _load_threat_data(self) -> Dict[str, Any]:
        """Load threat classification results."""
        threat_file = self.log_dir / "threat_model.json"
        if threat_file.exists():
            try:
                with open(threat_file, 'r') as f:
                    return {
                        'available': True,
                        'data': json.load(f)
                    }
            except Exception as e:
                logger.error(f"Error loading threat data: {e}")
        return {'available': False}

    def _load_password_data(self) -> Dict[str, Any]:
        """Load password analysis results."""
        password_file = self.log_dir / "password_analysis.json"
        if password_file.exists():
            try:
                with open(password_file, 'r') as f:
                    return {
                        'available': True,
                        'data': json.load(f)
                    }
            except Exception as e:
                logger.error(f"Error loading password data: {e}")
        return {'available': False}

    def _load_packet_data(self) -> Dict[str, Any]:
        """Load packet analysis results."""
        packet_file = self.log_dir / "packet_analysis.json"
        if packet_file.exists():
            try:
                with open(packet_file, 'r') as f:
                    data = json.load(f)
                    analysis = data.get('analysis', {})
                    return {
                        'available': True,
                        'data': data,
                        'total_packets': analysis.get('total_packets', 0),
                        'protocols': analysis.get('protocols', {}),
                        'concerns': len(data.get('security_concerns', []))
                    }
            except Exception as e:
                logger.error(f"Error loading packet data: {e}")
        return {'available': False}

    def _load_system_logs(self) -> Dict[str, Any]:
        """Load recent system logs."""
        central_log = self.log_dir / "centralized.log"
        if central_log.exists():
            try:
                with open(central_log, 'r') as f:
                    lines = f.readlines()
                    return {
                        'available': True,
                        'recent_lines': lines[-100:],  # Last 100 lines
                        'total_lines': len(lines)
                    }
            except Exception as e:
                logger.error(f"Error loading system logs: {e}")
        return {'available': False}

    def generate_ai_executive_summary(self, data: Dict[str, Any]) -> str:
        """
        Generate AI-powered executive summary using Cyber Hawk.

        Args:
            data: Aggregated scan data

        Returns:
            Executive summary text
        """
        if not self.ai_assistant:
            logger.info("AI assistant not available, generating basic summary")
            return self._generate_basic_summary(data)

        try:
            logger.info("Generating AI-powered executive summary")

            # Prepare context for AI
            context = {
                'vulnerability_findings': data['vulnerabilities'].get('total_findings', 0),
                'severity_breakdown': data['vulnerabilities'].get('severity_counts', {}),
                'anomalies_detected': data['anomalies'].get('anomaly_count', 0),
                'packet_concerns': data['packet_analysis'].get('concerns', 0),
                'timestamp': data['timestamp']
            }

            prompt = f"""Generate an executive summary for this security assessment:

Findings:
- Total vulnerabilities: {context['vulnerability_findings']}
- Critical: {context['severity_breakdown'].get('critical', 0)}
- High: {context['severity_breakdown'].get('high', 0)}
- Medium: {context['severity_breakdown'].get('medium', 0)}
- Low: {context['severity_breakdown'].get('low', 0)}
- Anomalies detected: {context['anomalies_detected']}
- Network concerns: {context['packet_concerns']}

Provide:
1. Overall security posture (1-2 sentences)
2. Top 3 critical findings
3. Recommended immediate actions

Keep it concise and professional for executive audience."""

            response = self.ai_assistant.chat(prompt, context=[])

            if response.get('success'):
                return response.get('response', self._generate_basic_summary(data))
            else:
                logger.warning("AI summary generation failed, using basic summary")
                return self._generate_basic_summary(data)

        except Exception as e:
            logger.error(f"Error generating AI summary: {e}")
            return self._generate_basic_summary(data)

    def _generate_basic_summary(self, data: Dict[str, Any]) -> str:
        """Generate basic summary without AI."""
        vuln_total = data['vulnerabilities'].get('total_findings', 0)
        severity = data['vulnerabilities'].get('severity_counts', {})
        anomalies = data['anomalies'].get('anomaly_count', 0)

        summary = f"""
## Executive Summary

**Assessment Date**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

**Overall Findings**:
- Total vulnerabilities identified: {vuln_total}
- Critical findings: {severity.get('critical', 0)}
- High severity: {severity.get('high', 0)}
- Medium severity: {severity.get('medium', 0)}
- Low severity: {severity.get('low', 0)}
- Anomalies detected: {anomalies}

**Security Posture**: {'CRITICAL' if severity.get('critical', 0) > 0 else 'NEEDS ATTENTION' if vuln_total > 0 else 'ACCEPTABLE'}

**Immediate Actions Required**:
1. Address all critical severity vulnerabilities
2. Review and investigate detected anomalies
3. Implement recommended security controls
"""
        return summary

    def create_vulnerability_chart(self, data: Dict[str, Any]) -> Optional[str]:
        """Create interactive vulnerability severity chart."""
        if not HAS_PLOTLY:
            return None

        try:
            severity = data['vulnerabilities'].get('severity_counts', {})

            if not severity or sum(severity.values()) == 0:
                return None

            # Create bar chart
            fig = go.Figure(data=[
                go.Bar(
                    x=list(severity.keys()),
                    y=list(severity.values()),
                    marker=dict(
                        color=['#ff0000', '#ff6600', '#ffff00', '#00ff00'],
                        line=dict(color='#00ffff', width=2)
                    ),
                    text=list(severity.values()),
                    textposition='auto',
                )
            ])

            fig.update_layout(
                title='Vulnerability Distribution by Severity',
                xaxis_title='Severity Level',
                yaxis_title='Count',
                plot_bgcolor='rgba(0,0,0,0.8)',
                paper_bgcolor='rgba(0,0,0,0.9)',
                font=dict(color='#00ff00', family='Courier New'),
                title_font=dict(color='#00ffff', size=20)
            )

            # Save to HTML
            chart_file = self.report_dir / 'vulnerability_chart.html'
            fig.write_html(str(chart_file))
            logger.info(f"Vulnerability chart saved: {chart_file}")

            return fig.to_html(include_plotlyjs='cdn', div_id='vuln-chart')

        except Exception as e:
            logger.error(f"Error creating vulnerability chart: {e}")
            return None

    def create_timeline_chart(self, data: Dict[str, Any]) -> Optional[str]:
        """Create interactive timeline of security events."""
        if not HAS_PLOTLY:
            return None

        try:
            # Create sample timeline data (in production, parse from logs)
            events = [
                {'time': datetime.now().replace(hour=9, minute=0), 'event': 'Reconnaissance Started', 'severity': 'info'},
                {'time': datetime.now().replace(hour=10, minute=30), 'event': 'Vulnerabilities Detected', 'severity': 'high'},
                {'time': datetime.now().replace(hour=12, minute=15), 'event': 'Anomalies Found', 'severity': 'medium'},
                {'time': datetime.now().replace(hour=14, minute=0), 'event': 'Analysis Complete', 'severity': 'info'},
            ]

            df = pd.DataFrame(events)

            # Color mapping
            colors = {'critical': '#ff0000', 'high': '#ff6600', 'medium': '#ffff00', 'low': '#00ff00', 'info': '#00ffff'}
            df['color'] = df['severity'].map(colors)

            fig = go.Figure()

            fig.add_trace(go.Scatter(
                x=df['time'],
                y=[1]*len(df),
                mode='markers+text',
                marker=dict(size=20, color=df['color'], line=dict(width=2, color='#ffffff')),
                text=df['event'],
                textposition='top center',
                textfont=dict(color='#00ff00'),
                hovertemplate='<b>%{text}</b><br>Time: %{x}<extra></extra>'
            ))

            fig.update_layout(
                title='Security Assessment Timeline',
                showlegend=False,
                plot_bgcolor='rgba(0,0,0,0.8)',
                paper_bgcolor='rgba(0,0,0,0.9)',
                font=dict(color='#00ff00', family='Courier New'),
                title_font=dict(color='#00ffff', size=20),
                yaxis=dict(showticklabels=False, showgrid=False),
                xaxis=dict(showgrid=True, gridcolor='rgba(0, 255, 0, 0.2)')
            )

            return fig.to_html(include_plotlyjs='cdn', div_id='timeline-chart')

        except Exception as e:
            logger.error(f"Error creating timeline chart: {e}")
            return None

    def create_protocol_pie_chart(self, data: Dict[str, Any]) -> Optional[str]:
        """Create interactive protocol distribution pie chart."""
        if not HAS_PLOTLY:
            return None

        try:
            packet_data = data['packet_analysis']
            if not packet_data.get('available'):
                return None

            protocols = packet_data.get('protocols', {})
            if not protocols:
                return None

            fig = go.Figure(data=[
                go.Pie(
                    labels=list(protocols.keys()),
                    values=list(protocols.values()),
                    marker=dict(
                        colors=['#00ff00', '#00ffff', '#ff6600', '#ffff00'],
                        line=dict(color='#ffffff', width=2)
                    ),
                    textfont=dict(color='#ffffff', size=14)
                )
            ])

            fig.update_layout(
                title='Network Protocol Distribution',
                plot_bgcolor='rgba(0,0,0,0.8)',
                paper_bgcolor='rgba(0,0,0,0.9)',
                font=dict(color='#00ff00', family='Courier New'),
                title_font=dict(color='#00ffff', size=20)
            )

            return fig.to_html(include_plotlyjs='cdn', div_id='protocol-chart')

        except Exception as e:
            logger.error(f"Error creating protocol chart: {e}")
            return None

    def generate_interactive_report(self) -> str:
        """
        Generate comprehensive interactive HTML report.

        Returns:
            Path to generated report file
        """
        logger.info("=" * 70)
        logger.info("  Enhanced Interactive Report Generation")
        logger.info("=" * 70)

        # Aggregate all data
        data = self.aggregate_scan_data()

        # Generate AI summary
        logger.info("Generating executive summary...")
        exec_summary = self.generate_ai_executive_summary(data)

        # Create visualizations
        logger.info("Creating interactive visualizations...")
        vuln_chart = self.create_vulnerability_chart(data)
        timeline_chart = self.create_timeline_chart(data)
        protocol_chart = self.create_protocol_pie_chart(data)

        # Generate report
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        report_file = self.report_dir / f"enhanced_report_{timestamp}.html"

        logger.info(f"Generating report: {report_file}")

        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(self._generate_html_template(
                data=data,
                exec_summary=exec_summary,
                vuln_chart=vuln_chart,
                timeline_chart=timeline_chart,
                protocol_chart=protocol_chart
            ))

        # Generate JSON export
        json_file = self.report_dir / f"report_data_{timestamp}.json"
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, default=str)

        logger.info("=" * 70)
        logger.info(f"✓ Report generated successfully!")
        logger.info(f"  HTML Report: {report_file}")
        logger.info(f"  JSON Data: {json_file}")
        logger.info(f"  Open in browser: file://{report_file.absolute()}")
        logger.info("=" * 70)

        return str(report_file)

    def _generate_html_template(self, data: Dict, exec_summary: str,
                                 vuln_chart: Optional[str], timeline_chart: Optional[str],
                                 protocol_chart: Optional[str]) -> str:
        """Generate complete HTML template."""

        # Convert markdown summary to HTML if needed
        exec_summary_html = exec_summary.replace('\n', '<br>')

        return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CyberSecToolKit - Enhanced Security Assessment Report</title>
    <script src="https://cdn.plot.ly/plotly-2.26.0.min.js"></script>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: 'Courier New', monospace;
            background: linear-gradient(135deg, #0a0e27 0%, #1a1e3e 100%);
            color: #00ff00;
            padding: 2rem;
            line-height: 1.6;
        }}

        .container {{
            max-width: 1400px;
            margin: 0 auto;
            background: rgba(0, 0, 0, 0.8);
            border: 2px solid #00ff00;
            border-radius: 10px;
            padding: 2rem;
            box-shadow: 0 0 30px rgba(0, 255, 0, 0.3);
        }}

        h1 {{
            color: #00ffff;
            text-align: center;
            margin-bottom: 1rem;
            text-shadow: 0 0 20px #00ffff;
            font-size: 2.5rem;
        }}

        h2 {{
            color: #00ffff;
            margin-top: 2rem;
            margin-bottom: 1rem;
            padding-bottom: 0.5rem;
            border-bottom: 2px solid #00ff00;
            text-shadow: 0 0 10px #00ffff;
        }}

        h3 {{
            color: #00ff00;
            margin-top: 1.5rem;
            margin-bottom: 0.5rem;
        }}

        .header {{
            text-align: center;
            margin-bottom: 2rem;
            padding-bottom: 1rem;
            border-bottom: 2px solid #00ff00;
        }}

        .subtitle {{
            color: #888;
            font-size: 1.1rem;
        }}

        .timestamp {{
            text-align: center;
            color: #888;
            margin: 1rem 0;
            font-size: 1rem;
        }}

        .executive-summary {{
            background: linear-gradient(135deg, rgba(0, 255, 255, 0.1) 0%, rgba(0, 255, 0, 0.1) 100%);
            border: 2px solid #00ffff;
            border-radius: 10px;
            padding: 2rem;
            margin: 2rem 0;
            box-shadow: 0 0 20px rgba(0, 255, 255, 0.3);
        }}

        .section {{
            margin: 2rem 0;
            padding: 1.5rem;
            background: rgba(0, 50, 0, 0.3);
            border-left: 4px solid #00ff00;
            border-radius: 5px;
        }}

        .chart-container {{
            margin: 2rem 0;
            padding: 1rem;
            background: rgba(0, 0, 0, 0.6);
            border: 1px solid #00ff00;
            border-radius: 10px;
        }}

        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1rem;
            margin: 2rem 0;
        }}

        .stat-card {{
            background: rgba(0, 50, 0, 0.4);
            border: 2px solid #00ff00;
            border-radius: 8px;
            padding: 1.5rem;
            text-align: center;
            transition: all 0.3s ease;
        }}

        .stat-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 5px 20px rgba(0, 255, 0, 0.4);
        }}

        .stat-value {{
            font-size: 2.5rem;
            color: #00ffff;
            font-weight: bold;
            text-shadow: 0 0 10px #00ffff;
        }}

        .stat-label {{
            color: #00ff00;
            margin-top: 0.5rem;
            font-size: 0.9rem;
        }}

        .severity-critical {{
            color: #ff0000;
            font-weight: bold;
        }}

        .severity-high {{
            color: #ff6600;
            font-weight: bold;
        }}

        .severity-medium {{
            color: #ffff00;
            font-weight: bold;
        }}

        .severity-low {{
            color: #00ff00;
            font-weight: bold;
        }}

        pre {{
            background: rgba(0, 0, 0, 0.6);
            border: 1px solid #00ff00;
            border-radius: 5px;
            padding: 1rem;
            overflow-x: auto;
            color: #00ff00;
            margin: 1rem 0;
            font-size: 0.9rem;
        }}

        .footer {{
            text-align: center;
            margin-top: 3rem;
            padding-top: 2rem;
            border-top: 1px solid #333;
            color: #666;
        }}

        .badge {{
            display: inline-block;
            padding: 0.3rem 0.8rem;
            border-radius: 20px;
            font-size: 0.85rem;
            margin: 0.2rem;
        }}

        .badge-success {{
            background: rgba(0, 255, 0, 0.2);
            border: 1px solid #00ff00;
            color: #00ff00;
        }}

        .badge-warning {{
            background: rgba(255, 255, 0, 0.2);
            border: 1px solid #ffff00;
            color: #ffff00;
        }}

        .badge-danger {{
            background: rgba(255, 0, 0, 0.2);
            border: 1px solid #ff0000;
            color: #ff0000;
        }}

        .badge-info {{
            background: rgba(0, 255, 255, 0.2);
            border: 1px solid #00ffff;
            color: #00ffff;
        }}

        .tab-container {{
            margin: 2rem 0;
        }}

        .tabs {{
            display: flex;
            border-bottom: 2px solid #00ff00;
            margin-bottom: 1rem;
        }}

        .tab {{
            padding: 1rem 2rem;
            cursor: pointer;
            background: rgba(0, 50, 0, 0.3);
            border: 1px solid #00ff00;
            border-bottom: none;
            margin-right: 0.5rem;
            transition: all 0.3s ease;
        }}

        .tab:hover {{
            background: rgba(0, 100, 0, 0.5);
        }}

        .tab.active {{
            background: rgba(0, 150, 0, 0.6);
            color: #00ffff;
        }}

        .tab-content {{
            display: none;
        }}

        .tab-content.active {{
            display: block;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🛡️ CyberSecToolKit</h1>
            <div class="subtitle">Enhanced Security Assessment Report</div>
            <div class="timestamp">Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</div>
            <div>
                <span class="badge badge-info">AI-Powered</span>
                <span class="badge badge-success">Interactive</span>
                <span class="badge badge-info">Real-Time Data</span>
            </div>
        </div>

        <!-- Executive Summary -->
        <div class="executive-summary">
            <h2>📊 Executive Summary</h2>
            {exec_summary_html}
        </div>

        <!-- Statistics Dashboard -->
        <h2>📈 Assessment Overview</h2>
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-value">{data['vulnerabilities'].get('total_findings', 0)}</div>
                <div class="stat-label">Total Vulnerabilities</div>
            </div>
            <div class="stat-card">
                <div class="stat-value severity-critical">{data['vulnerabilities'].get('severity_counts', {}).get('critical', 0)}</div>
                <div class="stat-label">Critical Severity</div>
            </div>
            <div class="stat-card">
                <div class="stat-value">{data['anomalies'].get('anomaly_count', 0)}</div>
                <div class="stat-label">Anomalies Detected</div>
            </div>
            <div class="stat-card">
                <div class="stat-value">{data['packet_analysis'].get('total_packets', 0)}</div>
                <div class="stat-label">Packets Analyzed</div>
            </div>
        </div>

        <!-- Interactive Visualizations -->
        {f'<div class="chart-container"><h2>📊 Vulnerability Distribution</h2>{vuln_chart}</div>' if vuln_chart else ''}

        {f'<div class="chart-container"><h2>⏱️ Assessment Timeline</h2>{timeline_chart}</div>' if timeline_chart else ''}

        {f'<div class="chart-container"><h2>🌐 Network Protocol Analysis</h2>{protocol_chart}</div>' if protocol_chart else ''}

        <!-- Detailed Findings Tabs -->
        <div class="tab-container">
            <h2>🔍 Detailed Findings</h2>
            <div class="tabs">
                <div class="tab active" onclick="showTab('reconnaissance')">Reconnaissance</div>
                <div class="tab" onclick="showTab('vulnerabilities')">Vulnerabilities</div>
                <div class="tab" onclick="showTab('anomalies')">Anomalies</div>
                <div class="tab" onclick="showTab('packets')">Network Traffic</div>
            </div>

            <div id="reconnaissance" class="tab-content active">
                <div class="section">
                    <h3>🔍 Network Reconnaissance Results</h3>
                    {f"<pre>{data['reconnaissance'].get('content', 'No data available')[:5000]}</pre>" if data['reconnaissance'].get('available') else '<p class="severity-medium">No reconnaissance data available</p>'}
                </div>
            </div>

            <div id="vulnerabilities" class="tab-content">
                <div class="section">
                    <h3>🛡️ Vulnerability Scan Results</h3>
                    <div class="stats-grid">
                        <div class="stat-card">
                            <div class="stat-value severity-critical">{data['vulnerabilities'].get('severity_counts', {}).get('critical', 0)}</div>
                            <div class="stat-label">Critical</div>
                        </div>
                        <div class="stat-card">
                            <div class="stat-value severity-high">{data['vulnerabilities'].get('severity_counts', {}).get('high', 0)}</div>
                            <div class="stat-label">High</div>
                        </div>
                        <div class="stat-card">
                            <div class="stat-value severity-medium">{data['vulnerabilities'].get('severity_counts', {}).get('medium', 0)}</div>
                            <div class="stat-label">Medium</div>
                        </div>
                        <div class="stat-card">
                            <div class="stat-value severity-low">{data['vulnerabilities'].get('severity_counts', {}).get('low', 0)}</div>
                            <div class="stat-label">Low</div>
                        </div>
                    </div>
                    {f"<pre>{data['vulnerabilities'].get('content', 'No data available')[:5000]}</pre>" if data['vulnerabilities'].get('available') else '<p class="severity-medium">No vulnerability data available</p>'}
                </div>
            </div>

            <div id="anomalies" class="tab-content">
                <div class="section">
                    <h3>🔬 Anomaly Detection Results</h3>
                    <p>Total Analyzed: <span class="severity-info">{data['anomalies'].get('total_analyzed', 0)}</span></p>
                    <p>Anomalies: <span class="severity-high">{data['anomalies'].get('anomaly_count', 0)}</span></p>
                    <p>Normal: <span class="severity-low">{data['anomalies'].get('normal_count', 0)}</span></p>
                    {f"<pre>{json.dumps(data['anomalies'].get('data', {}), indent=2)[:3000]}</pre>" if data['anomalies'].get('available') else '<p class="severity-medium">No anomaly data available</p>'}
                </div>
            </div>

            <div id="packets" class="tab-content">
                <div class="section">
                    <h3>🌐 Network Packet Analysis</h3>
                    <p>Packets Captured: <span class="severity-info">{data['packet_analysis'].get('total_packets', 0)}</span></p>
                    <p>Security Concerns: <span class="severity-high">{data['packet_analysis'].get('concerns', 0)}</span></p>
                    {f"<pre>{json.dumps(data['packet_analysis'].get('data', {}), indent=2)[:3000]}</pre>" if data['packet_analysis'].get('available') else '<p class="severity-medium">No packet analysis data available</p>'}
                </div>
            </div>
        </div>

        <!-- Footer -->
        <div class="footer">
            <p>🦅 Powered by Cyber Hawk AI Assistant | CyberSecToolKit v2.0</p>
            <p style="font-size: 0.9rem; margin-top: 0.5rem;">Red Team, Blue Team, Purple Team - We Don't Discriminate! 🚀</p>
            <p style="font-size: 0.8rem; margin-top: 0.5rem; color: #444;">Educational Platform | AUTHORIZED USE ONLY</p>
        </div>
    </div>

    <script>
        function showTab(tabName) {{
            // Hide all tab contents
            const contents = document.querySelectorAll('.tab-content');
            contents.forEach(content => content.classList.remove('active'));

            // Deactivate all tabs
            const tabs = document.querySelectorAll('.tab');
            tabs.forEach(tab => tab.classList.remove('active'));

            // Show selected tab content
            document.getElementById(tabName).classList.add('active');

            // Activate selected tab
            event.target.classList.add('active');
        }}
    </script>
</body>
</html>
"""


def main():
    """Main function for enhanced report generation."""
    logger.info("=" * 70)
    logger.info("  CyberSecToolKit - Enhanced Reporting Engine")
    logger.info("=" * 70)

    # Allow custom log directory as command line argument
    log_dir = sys.argv[1] if len(sys.argv) > 1 else "./logs"

    # Create report generator
    generator = EnhancedReportGenerator(log_dir=log_dir)

    # Generate report
    report_file = generator.generate_interactive_report()

    logger.info("")
    logger.info("Report generation complete!")
    logger.info(f"Open the report in your browser to view interactive visualizations")

    return 0


if __name__ == '__main__':
    sys.exit(main())
