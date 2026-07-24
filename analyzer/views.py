

import pandas as pd
from django.shortcuts import render

def upload_csv(request):
  
    if request.method == "POST":

        uploaded_file = request.FILES["csv_file"]
        df = pd.read_csv(uploaded_file)

        context = {
            "filename": uploaded_file.name,
            "filesize": uploaded_file.size,
            "rows": len(df),
            "columns": len(df.columns),
            "column_names": df.columns.tolist(),
            "preview": df.head().to_html(classes="table")
        }

        return render(request, "analyzer/upload.html", context)

    return render(request, "analyzer/upload.html")


