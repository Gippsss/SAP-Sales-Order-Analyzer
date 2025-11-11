import plotly.graph_objects as go
import plotly.express as px
import plotly.utils
import json

def create_sales_over_time_chart(sales_data):
    if sales_data.empty:
        fig = go.Figure()
        fig.add_annotation(
            text="No data available",
            xref="paper", yref="paper",
            x=0.5, y=0.5, showarrow=False,
            font=dict(size=20)
        )
        return json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=sales_data['YearMonth'],
        y=sales_data['NetValue'],
        mode='lines+markers',
        name='Sales',
        line=dict(color='#3b82f6', width=3),
        marker=dict(size=8),
        fill='tozeroy',
        fillcolor='rgba(59, 130, 246, 0.1)'
    ))
    
    fig.update_layout(
        title='Sales Over Time',
        xaxis_title='Month',
        yaxis_title='Revenue',
        hovermode='x unified',
        plot_bgcolor='white',
        paper_bgcolor='white',
        font=dict(family="Arial, sans-serif", size=12),
        height=400,
        margin=dict(l=50, r=50, t=50, b=50)
    )
    
    fig.update_xaxes(showgrid=True, gridcolor='#f0f0f0')
    fig.update_yaxes(showgrid=True, gridcolor='#f0f0f0')
    
    return json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)

def create_top_products_chart(products_data):
    if products_data.empty:
        fig = go.Figure()
        fig.add_annotation(
            text="No data available",
            xref="paper", yref="paper",
            x=0.5, y=0.5, showarrow=False,
            font=dict(size=20)
        )
        return json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        y=products_data['Material'],
        x=products_data['NetValue'],
        orientation='h',
        marker=dict(
            color=products_data['NetValue'],
            colorscale='Blues',
            showscale=False
        ),
        text=products_data['NetValue'].apply(lambda x: f'${x:,.2f}'),
        textposition='auto',
    ))
    
    fig.update_layout(
        title='Top Products by Revenue',
        xaxis_title='Revenue',
        yaxis_title='Product',
        plot_bgcolor='white',
        paper_bgcolor='white',
        font=dict(family="Arial, sans-serif", size=12),
        height=400,
        margin=dict(l=150, r=50, t=50, b=50)
    )
    
    fig.update_xaxes(showgrid=True, gridcolor='#f0f0f0')
    fig.update_yaxes(showgrid=False)
    
    return json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)

def create_regional_distribution_chart(regional_data):
    if regional_data.empty:
        fig = go.Figure()
        fig.add_annotation(
            text="No data available",
            xref="paper", yref="paper",
            x=0.5, y=0.5, showarrow=False,
            font=dict(size=20)
        )
        return json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)
    
    colors = ['#3b82f6', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6', '#ec4899']
    
    fig = go.Figure(data=[go.Pie(
        labels=regional_data['Region'],
        values=regional_data['NetValue'],
        hole=0.3,
        marker=dict(colors=colors[:len(regional_data)]),
        textinfo='label+percent',
        textposition='auto',
        hovertemplate='<b>%{label}</b><br>Revenue: $%{value:,.2f}<br>Percentage: %{percent}<extra></extra>'
    )])
    
    fig.update_layout(
        title='Regional Sales Distribution',
        plot_bgcolor='white',
        paper_bgcolor='white',
        font=dict(family="Arial, sans-serif", size=12),
        height=400,
        showlegend=True,
        legend=dict(
            orientation="v",
            yanchor="middle",
            y=0.5,
            xanchor="left",
            x=1.05
        )
    )
    
    return json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)
