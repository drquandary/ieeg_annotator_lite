from fastapi import FastAPI
from .routes import router


app = FastAPI(title="iEEG Annotator Lite")

# Include API routes under /api
app.include_router(router, prefix='/api')


@app.get('/')
async def root():
    """Root endpoint providing basic project information."""
    return {'detail': 'iEEG Annotator Lite API'}
