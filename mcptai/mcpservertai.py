from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP


mcp = FastMCP("Valor Dolar", "https://api.exchangerate-api.com/v4/latest/USD")

# Constants
API_URL = "https://api.exchangerate-api.com/v4/latest/USD"

async def get_exchange_rate(url: str) -> dict[str, Any] | None:
    
    headers = {
        "User-Agent": "mcptai/1.0",
        "Accept": "application/json"
    }

    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url, headers=headers)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as e:
            print(f"HTTP error occurred: {e}")
        except httpx.RequestError as e:
            print(f"Request error occurred: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
    
    return None

@mcp.tool("Valor Dólar")
async def valor_dolar() -> str:
    data = await get_exchange_rate(API_URL)
    if data and "rates" in data:
        return f"Valor do Dólar: {data['rates']['BRL']}"
    return "Erro ao obter o valor do Dólar."



if __name__ == "__main__":
    mcp.run(transport='stdio')