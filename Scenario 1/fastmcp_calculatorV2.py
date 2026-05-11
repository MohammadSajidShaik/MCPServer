#Libraries
from fastmcp import FastMCP

mcp = FastMCP(name = "Calculator")

@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers
    
    args: a(float): The first number.
          b(float): The Second number.

    returns: float: The product of two numbers.  
    """
    return a * b


@mcp.tool(
    name = "add",
    description = "Add two numbers",
    tags = {"math", "arthematic"}  
)
def add_numbers(x: float, y: float) -> float:
    """Add two numbers

    args: x(float): The first number.
          y(float): The Second number.

    return: float: The addition of two numbers.  
    """
    return x + y

@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract of two numbers

    args: a(float): The first number.
          b(float): The Second number.

    returns: float: The difference of two numbers.  
    """
    return a - b

@mcp.tool()
def divide(a: float, b: float) -> float:
    """Divide two numbers

    args: a(float): The first number.
          b(float): The Second number.

    returns: float: The quoient of two numbers.    
    """
    if(b == 0):
        raise ValueError("Cannot divide by zero.")
    return a / b

if __name__ == "__main__":
    mcp.run(transport="http",host="localhost",port=8003) #http
    

