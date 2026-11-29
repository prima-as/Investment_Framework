import plotly.graph_objects as go

def create_line_chart(data, title, yaxis_title):
    """
    Create standard plotly line chart.
    """
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data,
            mode="lines",
            name=title
        )
    )

    fig.update_layout(
        template="plotly_dark",
        height=500,
        xaxis_title="Date",
        yaxis_title=yaxis_title,
        margin=dict(
            l=20,
            r=20,
            t=20,
            b=20
        )
    )

    return fig