#!/usr/bin/env python3
"""
CyberSecToolKit - Advanced Visualization Engine
Multi-Agent Code Perfection System - Batch B6: Advanced Features

Capabilities:
- Interactive 3D network topology visualization
- Real-time security metrics dashboards
- Threat intelligence heatmaps
- Attack pattern analysis
- Performance graphs and charts
- SOC/NOC operational dashboards

Libraries:
- Plotly: Interactive 3D graphs
- Matplotlib: Static graphs
- NetworkX: Network graph analysis
- Pandas: Data manipulation
"""

import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import pandas as pd
import numpy as np
import json
import os
from datetime import datetime, timedelta
import sys

# Add scripts to path
sys.path.insert(0, os.path.dirname(__file__))


class VisualizationEngine:
    """
    Advanced visualization engine for cybersecurity data
    Supports 2D, 3D, interactive, and animated visualizations
    """

    def __init__(self, output_dir='./static/visualizations'):
        """Initialize visualization engine"""
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)

        # Cyberpunk color scheme
        self.colors = {
            'primary': '#00ff41',      # Matrix green
            'secondary': '#ff006e',    # Cyber pink
            'tertiary': '#8338ec',     # Purple
            'warning': '#ffbe0b',      # Yellow
            'danger': '#ff0054',       # Red
            'info': '#3a86ff',         # Blue
            'background': '#0d1117',   # Dark
            'text': '#c9d1d9'          # Light gray
        }

    def create_3d_network_topology(self, nodes, edges, title="Network Topology", interactive=True):
        """
        Create interactive 3D network topology visualization

        Args:
            nodes: List of dicts with keys: id, label, type, status
            edges: List of dicts with keys: source, target, weight
            title: Graph title
            interactive: Whether to make it interactive

        Returns:
            dict: {html: HTML string, filename: output file}
        """
        # Create NetworkX graph
        G = nx.Graph()

        # Add nodes with attributes
        for node in nodes:
            G.add_node(
                node['id'],
                label=node.get('label', node['id']),
                type=node.get('type', 'unknown'),
                status=node.get('status', 'active')
            )

        # Add edges
        for edge in edges:
            G.add_edge(
                edge['source'],
                edge['target'],
                weight=edge.get('weight', 1)
            )

        # 3D spring layout
        pos = nx.spring_layout(G, dim=3, seed=42)

        # Extract coordinates
        node_x = [pos[node][0] for node in G.nodes()]
        node_y = [pos[node][1] for node in G.nodes()]
        node_z = [pos[node][2] for node in G.nodes()]

        # Create edge traces
        edge_traces = []
        for edge in G.edges():
            x0, y0, z0 = pos[edge[0]]
            x1, y1, z1 = pos[edge[1]]

            edge_trace = go.Scatter3d(
                x=[x0, x1, None],
                y=[y0, y1, None],
                z=[z0, z1, None],
                mode='lines',
                line=dict(color=self.colors['info'], width=2),
                hoverinfo='none',
                showlegend=False
            )
            edge_traces.append(edge_trace)

        # Node colors based on status
        node_colors = []
        for node in G.nodes():
            status = G.nodes[node].get('status', 'active')
            if status == 'active':
                node_colors.append(self.colors['primary'])
            elif status == 'warning':
                node_colors.append(self.colors['warning'])
            elif status == 'critical':
                node_colors.append(self.colors['danger'])
            else:
                node_colors.append(self.colors['text'])

        # Node labels
        node_labels = [G.nodes[node].get('label', node) for node in G.nodes()]

        # Create node trace
        node_trace = go.Scatter3d(
            x=node_x,
            y=node_y,
            z=node_z,
            mode='markers+text',
            marker=dict(
                size=10,
                color=node_colors,
                line=dict(color='white', width=2)
            ),
            text=node_labels,
            textposition='top center',
            hoverinfo='text',
            hovertext=[f"{label}<br>Type: {G.nodes[node].get('type')}"
                       for node, label in zip(G.nodes(), node_labels)]
        )

        # Create figure
        fig = go.Figure(data=edge_traces + [node_trace])

        fig.update_layout(
            title=dict(
                text=title,
                font=dict(size=24, color=self.colors['primary'])
            ),
            showlegend=False,
            hovermode='closest',
            scene=dict(
                xaxis=dict(showbackground=False, showticklabels=False, showgrid=False),
                yaxis=dict(showbackground=False, showticklabels=False, showgrid=False),
                zaxis=dict(showbackground=False, showticklabels=False, showgrid=False),
                bgcolor=self.colors['background']
            ),
            paper_bgcolor=self.colors['background'],
            plot_bgcolor=self.colors['background'],
            font=dict(color=self.colors['text'])
        )

        # Save to file
        filename = f"network_topology_3d_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        filepath = os.path.join(self.output_dir, filename)
        fig.write_html(filepath)

        return {
            'html': fig.to_html(include_plotlyjs='cdn'),
            'filename': filename,
            'filepath': filepath
        }

    def create_threat_heatmap(self, threat_data, title="Threat Intelligence Heatmap"):
        """
        Create interactive threat intelligence heatmap

        Args:
            threat_data: DataFrame or dict with threat data
            title: Heatmap title

        Returns:
            dict: {html: HTML string, filename: output file}
        """
        if isinstance(threat_data, dict):
            df = pd.DataFrame(threat_data)
        else:
            df = threat_data

        # Create heatmap
        fig = go.Figure(data=go.Heatmap(
            z=df.values if hasattr(df, 'values') else df,
            x=df.columns.tolist() if hasattr(df, 'columns') else None,
            y=df.index.tolist() if hasattr(df, 'index') else None,
            colorscale=[
                [0, self.colors['info']],
                [0.5, self.colors['warning']],
                [1, self.colors['danger']]
            ],
            hoverongaps=False
        ))

        fig.update_layout(
            title=dict(
                text=title,
                font=dict(size=20, color=self.colors['primary'])
            ),
            paper_bgcolor=self.colors['background'],
            plot_bgcolor=self.colors['background'],
            font=dict(color=self.colors['text'])
        )

        # Save
        filename = f"threat_heatmap_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        filepath = os.path.join(self.output_dir, filename)
        fig.write_html(filepath)

        return {
            'html': fig.to_html(include_plotlyjs='cdn'),
            'filename': filename,
            'filepath': filepath
        }

    def create_realtime_metrics_dashboard(self, metrics_history):
        """
        Create real-time SOC/NOC metrics dashboard

        Args:
            metrics_history: List of dicts with timestamp and metric values

        Returns:
            dict: {html: HTML string, filename: output file}
        """
        df = pd.DataFrame(metrics_history)

        # Create subplots
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=(
                'CPU Usage', 'Memory Usage',
                'Network Traffic', 'Threat Events'
            ),
            specs=[[{'type': 'scatter'}, {'type': 'scatter'}],
                   [{'type': 'scatter'}, {'type': 'scatter'}]]
        )

        # Add traces
        if 'cpu_usage' in df.columns:
            fig.add_trace(
                go.Scatter(
                    x=df['timestamp'], y=df['cpu_usage'],
                    name='CPU', line=dict(color=self.colors['primary'], width=3),
                    fill='tozeroy'
                ),
                row=1, col=1
            )

        if 'memory_usage' in df.columns:
            fig.add_trace(
                go.Scatter(
                    x=df['timestamp'], y=df['memory_usage'],
                    name='Memory', line=dict(color=self.colors['secondary'], width=3),
                    fill='tozeroy'
                ),
                row=1, col=2
            )

        if 'network_traffic' in df.columns:
            fig.add_trace(
                go.Scatter(
                    x=df['timestamp'], y=df['network_traffic'],
                    name='Network', line=dict(color=self.colors['info'], width=3),
                    fill='tozeroy'
                ),
                row=2, col=1
            )

        if 'threat_events' in df.columns:
            fig.add_trace(
                go.Scatter(
                    x=df['timestamp'], y=df['threat_events'],
                    name='Threats', line=dict(color=self.colors['danger'], width=3),
                    mode='lines+markers'
                ),
                row=2, col=2
            )

        fig.update_layout(
            height=600,
            title_text="SOC/NOC Real-Time Metrics Dashboard",
            title_font=dict(size=24, color=self.colors['primary']),
            showlegend=False,
            paper_bgcolor=self.colors['background'],
            plot_bgcolor=self.colors['background'],
            font=dict(color=self.colors['text'])
        )

        # Update axes
        fig.update_xaxes(showgrid=True, gridcolor='#30363d')
        fig.update_yaxes(showgrid=True, gridcolor='#30363d')

        # Save
        filename = f"metrics_dashboard_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        filepath = os.path.join(self.output_dir, filename)
        fig.write_html(filepath)

        return {
            'html': fig.to_html(include_plotlyjs='cdn'),
            'filename': filename,
            'filepath': filepath
        }

    def create_attack_pattern_3d(self, attack_data):
        """
        Create 3D attack pattern visualization

        Args:
            attack_data: List of dicts with x, y, z, type, severity

        Returns:
            dict: {html: HTML string, filename: output file}
        """
        df = pd.DataFrame(attack_data)

        # Color mapping by severity
        severity_colors = {
            'low': self.colors['info'],
            'medium': self.colors['warning'],
            'high': self.colors['danger'],
            'critical': '#ff0000'
        }

        colors = [severity_colors.get(s, self.colors['text']) for s in df.get('severity', ['low'] * len(df))]

        # Create 3D scatter
        fig = go.Figure(data=[go.Scatter3d(
            x=df['x'],
            y=df['y'],
            z=df['z'],
            mode='markers',
            marker=dict(
                size=df.get('size', 10),
                color=colors,
                line=dict(color='white', width=1)
            ),
            text=df.get('type', 'Unknown'),
            hovertemplate='<b>%{text}</b><br>X: %{x}<br>Y: %{y}<br>Z: %{z}<extra></extra>'
        )])

        fig.update_layout(
            title=dict(
                text="3D Attack Pattern Analysis",
                font=dict(size=24, color=self.colors['primary'])
            ),
            scene=dict(
                xaxis_title='Time (hours)',
                yaxis_title='Target Systems',
                zaxis_title='Attack Intensity',
                bgcolor=self.colors['background']
            ),
            paper_bgcolor=self.colors['background'],
            font=dict(color=self.colors['text'])
        )

        # Save
        filename = f"attack_pattern_3d_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        filepath = os.path.join(self.output_dir, filename)
        fig.write_html(filepath)

        return {
            'html': fig.to_html(include_plotlyjs='cdn'),
            'filename': filename,
            'filepath': filepath
        }

    def create_security_timeline(self, events):
        """
        Create interactive security events timeline

        Args:
            events: List of dicts with timestamp, event_type, severity, description

        Returns:
            dict: {html: HTML string, filename: output file}
        """
        df = pd.DataFrame(events)

        # Sort by timestamp
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df = df.sort_values('timestamp')

        # Color by severity
        severity_colors = {
            'info': self.colors['info'],
            'warning': self.colors['warning'],
            'critical': self.colors['danger']
        }

        fig = go.Figure()

        for severity in df['severity'].unique():
            severity_df = df[df['severity'] == severity]

            fig.add_trace(go.Scatter(
                x=severity_df['timestamp'],
                y=[severity] * len(severity_df),
                mode='markers+text',
                name=severity.capitalize(),
                marker=dict(
                    size=15,
                    color=severity_colors.get(severity, self.colors['text']),
                    line=dict(color='white', width=2)
                ),
                text=severity_df['event_type'],
                textposition='top center',
                hovertemplate='<b>%{text}</b><br>Time: %{x}<br>%{customdata}<extra></extra>',
                customdata=severity_df['description']
            ))

        fig.update_layout(
            title=dict(
                text="Security Events Timeline",
                font=dict(size=24, color=self.colors['primary'])
            ),
            xaxis_title="Time",
            yaxis_title="Severity",
            hovermode='closest',
            paper_bgcolor=self.colors['background'],
            plot_bgcolor=self.colors['background'],
            font=dict(color=self.colors['text'])
        )

        # Save
        filename = f"security_timeline_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        filepath = os.path.join(self.output_dir, filename)
        fig.write_html(filepath)

        return {
            'html': fig.to_html(include_plotlyjs='cdn'),
            'filename': filename,
            'filepath': filepath
        }


# Singleton instance
_viz_engine_instance = None


def get_visualization_engine():
    """Get or create visualization engine singleton"""
    global _viz_engine_instance
    if _viz_engine_instance is None:
        _viz_engine_instance = VisualizationEngine()
    return _viz_engine_instance


if __name__ == "__main__":
    # Test visualizations
    viz = get_visualization_engine()

    print("=" * 70)
    print("  CyberSecToolKit - Visualization Engine Test")
    print("=" * 70)

    # Test 1: 3D Network Topology
    print("\n[1] Creating 3D network topology...")
    nodes = [
        {'id': 'router', 'label': 'Router', 'type': 'network', 'status': 'active'},
        {'id': 'server1', 'label': 'Web Server', 'type': 'server', 'status': 'active'},
        {'id': 'server2', 'label': 'DB Server', 'type': 'server', 'status': 'warning'},
        {'id': 'firewall', 'label': 'Firewall', 'type': 'security', 'status': 'active'},
        {'id': 'client1', 'label': 'Client 1', 'type': 'client', 'status': 'active'},
    ]
    edges = [
        {'source': 'router', 'target': 'firewall', 'weight': 10},
        {'source': 'firewall', 'target': 'server1', 'weight': 8},
        {'source': 'firewall', 'target': 'server2', 'weight': 7},
        {'source': 'router', 'target': 'client1', 'weight': 5},
    ]
    result = viz.create_3d_network_topology(nodes, edges)
    print(f"✓ Created: {result['filename']}")

    # Test 2: Metrics Dashboard
    print("\n[2] Creating metrics dashboard...")
    metrics = []
    for i in range(60):
        metrics.append({
            'timestamp': (datetime.now() - timedelta(minutes=60-i)).isoformat(),
            'cpu_usage': 20 + np.random.rand() * 30,
            'memory_usage': 40 + np.random.rand() * 20,
            'network_traffic': 100 + np.random.rand() * 50,
            'threat_events': np.random.randint(0, 5)
        })
    result = viz.create_realtime_metrics_dashboard(metrics)
    print(f"✓ Created: {result['filename']}")

    print(f"\n✓ All visualizations saved to: {viz.output_dir}")
    print("=" * 70)
