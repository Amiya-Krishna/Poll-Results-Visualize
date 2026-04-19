import plotly.express as px

def tool_chart(df):
    if "Preferred Tool" not in df:
        return None
    return px.histogram(df, x="Preferred Tool", color="Preferred Tool")

def rating_chart(df):
    if "Satisfaction" not in df:
        return None
    return px.histogram(df, x="Satisfaction", nbins=5)