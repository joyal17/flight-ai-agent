import httpx
async def get_all_flights():
    url="https://opensky-network.org/api/states/all"
    

    async with httpx.AsyncClient(timeout=10.0) as client:
        try: 
            response= await client.get(url)
            response.raise_for_status()
            return response.json()

        except httpx.HTTPStatusError as e:
            print(f"HTTP error: {e}")
            raise Exception("Opensky returned an HTTP error") from e 
            

        except httpx.ConnectError as e:
            print(f"Connection error: {e}")
            raise Exception("Could not connect to OpenSky") from e
           

        except httpx.TimeoutException as e:
            print(f"Timeout error: {e}")
            raise Exception("OpenSky request timed out") from e 
            
    
