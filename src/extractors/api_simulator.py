from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI()

class ClimateData(BaseModel):
    timestamp: str
    country: str
    avg_temperature: float
    co2_emissions: float
    precipitation: float
    extreme_events: str

@app.get("/climate_data")
async def get_climate_data():
    # Simulação de dados do Kaggle
    return [
        {
            "timestamp": "2023-01-01T00:00:00Z",
            "country": "Brazil",
            "avg_temperature": 25.5,
            "co2_emissions": 400.1,
            "precipitation": 10.2,
            "extreme_events": "None"
        },
        {
            "timestamp": "2023-01-02T00:00:00Z",
            "country": "USA",
            "avg_temperature": 10.3,
            "co2_emissions": 500.5,
            "precipitation": 5.1,
            "extreme_events": "Snowstorm"
        }
    ]

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)


