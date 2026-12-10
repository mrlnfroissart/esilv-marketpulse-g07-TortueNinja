"""MarketPulse Dash dashboard.

Presentation only: consumes build_market_snapshot(), never calls a provider
and never recalculates an analytical value.
"""

import plotly.graph_objects as go
from dash import Dash, dcc, html

from main import build_market_snapshot

snapshot = build_market_snapshot()

provider = snapshot["provider"]
lookback = snapshot["lookback"]
interval = snapshot["interval"]

instrument = snapshot["instrument"]
benchmark = snapshot["benchmark"]

instrument_return = snapshot["instrument_return"]
benchmark_return = snapshot["benchmark_return"]
relative_performance = snapshot["relative_performance"]

instrument_base_100 = snapshot["instrument_base_100"]
benchmark_base_100 = snapshot["benchmark_base_100"]


def indicator(title, value):
    return html.Div(
        [
            html.H3(title, style={"margin": "0 0 4px 0", "fontSize": "15px"}),
            html.P(value, style={"margin": 0, "fontSize": "26px", "fontWeight": "bold"}),
        ],
        style={
            "border": "1px solid #d0d7de",
            "borderRadius": "8px",
            "padding": "12px 16px",
            "minWidth": "180px",
        },
    )


context = html.Div(
    [
        html.P(f"Provider: {provider}"),
        html.P(f"Instrument: {instrument['ticker']} - {instrument['name']}"),
        html.P(f"Benchmark: {benchmark['ticker']} - {benchmark['name']}"),
        html.P(f"Lookback: {lookback}"),
        html.P(f"Interval: {interval}"),
    ]
)

performance = html.Div(
    [
        indicator("Instrument Return", f"{instrument_return:+.2f}%"),
        indicator("Benchmark Return", f"{benchmark_return:+.2f}%"),
        indicator("Relative Performance", f"{relative_performance:+.2f} pts"),
    ],
    style={"display": "flex", "gap": "16px", "flexWrap": "wrap"},
)

figure = go.Figure()
figure.add_trace(
    go.Scatter(
        x=[row["date"] for row in instrument_base_100],
        y=[row["value"] for row in instrument_base_100],
        mode="lines",
        name=instrument["ticker"],
    )
)
figure.add_trace(
    go.Scatter(
        x=[row["date"] for row in benchmark_base_100],
        y=[row["value"] for row in benchmark_base_100],
        mode="lines",
        name=benchmark["ticker"],
    )
)
figure.update_layout(
    title="Instrument vs Benchmark - Base 100",
    xaxis_title="Date",
    yaxis_title="Base 100",
)

app = Dash(__name__)
app.title = "MarketPulse"

app.layout = html.Div(
    [
        html.H1("MarketPulse"),
        html.P("Instrument vs Benchmark market comparison"),
        context,
        performance,
        dcc.Graph(figure=figure),
    ],
    style={"fontFamily": "sans-serif", "maxWidth": "960px", "margin": "0 auto"},
)


if __name__ == "__main__":
    app.run(debug=False)
