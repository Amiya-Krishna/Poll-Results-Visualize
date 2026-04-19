def get_kpis(df):
    total = len(df)

    avg_rating = df["Satisfaction"].mean() if "Satisfaction" in df.columns else 0

    top_tool = (
        df["Preferred Tool"].mode()[0]
        if "Preferred Tool" in df.columns
        else "N/A"
    )

    return {
        "total": total,
        "avg_rating": avg_rating,
        "top_tool": top_tool
    }