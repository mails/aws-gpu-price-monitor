from fastapi import FastAPI, Query, Request
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from typing import List, Optional
import os

# Add project root to path
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import settings
from src.database import PriceDatabase
from src.visualizer import PriceVisualizer


app = FastAPI(title="AWS GPU 价格监控")

# Set up templates
templates = Jinja2Templates(directory=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "templates"))

# Mount static files
os.makedirs(settings.STATIC_DIR, exist_ok=True)
app.mount("/static", StaticFiles(directory=settings.STATIC_DIR), name="static")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """Home page: show price trend chart"""
    db = PriceDatabase(settings.DB_PATH)
    visualizer = PriceVisualizer(db)

    # Get latest prices
    latest_prices = db.get_latest_prices()

    return templates.TemplateResponse("index.html", {
        "request": request,
        "gpu_models": list(settings.GPU_MODELS.keys()),
        "latest_prices": latest_prices
    })


@app.get("/chart")
async def get_chart(
    models: Optional[List[str]] = Query(None),
    dimension: str = Query("hour"),
    format: str = Query("html")
):
    """Get chart as HTML or PNG"""
    db = PriceDatabase(settings.DB_PATH)
    visualizer = PriceVisualizer(db)

    if not models:
        models = list(settings.GPU_MODELS.keys())

    fig = visualizer.generate_line_chart(
        gpu_models=models,
        time_dimension=dimension,
        max_points=settings.CHART_MAX_POINTS
    )

    if format == "png":
        output_path = os.path.join(settings.STATIC_DIR, "chart.png")
        visualizer.save_png(fig, output_path)
        return FileResponse(output_path, media_type="image/png")
    else:
        output_path = os.path.join(settings.STATIC_DIR, "chart.html")
        visualizer.save_html(fig, output_path)
        return FileResponse(output_path, media_type="text/html")


@app.get("/detail/{gpu_model}", response_class=HTMLResponse)
async def detail(request: Request, gpu_model: str):
    """Detail page for single GPU model"""
    db = PriceDatabase(settings.DB_PATH)
    visualizer = PriceVisualizer(db)

    latest_prices = db.get_latest_prices()
    stats = visualizer.get_stats(gpu_model, days=30)
    history = db.get_history(gpu_model, days=30)

    return templates.TemplateResponse("detail.html", {
        "request": request,
        "gpu_model": gpu_model,
        "latest_prices": latest_prices,
        "stats": stats,
        "history": history
    })


@app.get("/chart/{gpu_model}")
async def get_model_chart(
    gpu_model: str,
    dimension: str = Query("hour"),
    format: str = Query("html")
):
    """Get chart for specific model"""
    db = PriceDatabase(settings.DB_PATH)
    visualizer = PriceVisualizer(db)

    fig = visualizer.generate_line_chart(
        gpu_models=[gpu_model],
        time_dimension=dimension,
        max_points=settings.CHART_MAX_POINTS
    )

    if format == "png":
        output_path = os.path.join(settings.STATIC_DIR, f"{gpu_model}_chart.png")
        visualizer.save_png(fig, output_path)
        return FileResponse(output_path, media_type="image/png")
    else:
        output_path = os.path.join(settings.STATIC_DIR, f"{gpu_model}_chart.html")
        visualizer.save_html(fig, output_path)
        return FileResponse(output_path, media_type="text/html")


@app.get("/api/prices/latest")
async def latest_prices():
    """API: Get latest prices"""
    db = PriceDatabase(settings.DB_PATH)
    return db.get_latest_prices()


@app.get("/api/prices/history")
async def price_history(
    gpu_model: str,
    days: int = 30
):
    """API: Get historical data"""
    db = PriceDatabase(settings.DB_PATH)
    return db.get_history(gpu_model, days=days)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=settings.WEB_HOST, port=settings.WEB_PORT)
