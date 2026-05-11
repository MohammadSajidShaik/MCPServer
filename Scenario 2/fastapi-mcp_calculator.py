#HTTP
from fastapi import FastAPI
from fastapi_mcp import FastApiMCP

#Lets make a FastAPI app (that means API) first

app = FastAPI(title = "Calculator API")

@app.post("/multiply")
def multiply_numbers(a: float, b: float):
    """
    Multiplies two numbers and return the result.
    """

    result = a * b
    return {"result": result}

@app.post("/add")
def add_numbers(a: float, b: float):
    """
    Adding two numbers and return the result.
    """
    result = a + b
    return {"result": result}

@app.post("/subtract")
def subtract_numbers(a: float, b: float):
    """
    Subtracts two numbers and return the result.
    """
    result = a - b
    return {"result": result}

@app.post("/divide")
def divide_numbers(a: float, b: float):
    """
    Divides two numbers and return the result.
    """
    result = a/b
    return {"result": result}

#converting into mcp
mcp = FastApiMCP(app, name="Calculator MCP")
mcp.mount_http()
mcp.mount_sse()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8002)

