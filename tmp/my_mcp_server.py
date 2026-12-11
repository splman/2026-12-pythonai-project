import json
from random import randint
import sqlite3
from fastmcp import FastMCP
DB_PATH = "C:\\Users\\User\\PycharmProjects\\2026-12-pythonai-project\\tmp\\shop.db"

mcp = FastMCP("My MCP Server")

@mcp.tool
def greet(name: str) -> str:
    """
    Greets the person with the given name.
    :param name: The name of the person to greet.
    :return: A greeting message for the person with the given name.
    call it whenever you want to greet the user.
    """
    return f"Hello {name}!"


@mcp.tool
def generate_random_number(how_may: int) -> int:
    """
    Generates a random number between 1 and the given number.
    :param how_may: The upper limit for the random number.
    :return: A random number between 1 and the given number.
    """

    return randint(1, how_may)


@mcp.tool
def get_from_database(firstname: str) -> list[str]:
    """
    Retrieves data from the database based on the given firstname.
    :param firstname: The firstname for retrieving data.
    :return: A list of results matching the firstname.
    """
    # Actual database retrieval logic
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE firstname=?", (firstname,))
    results = cursor.fetchall()
    conn.close()
    return [json.dumps(dict(zip(
        ("id", "firstname", "lastname", "group", "gender", "birthdate",
         "ssn", "email", "phone"),
        result,
    ))) for result in results]



if __name__ == "__main__":
    mcp.run(transport="http", port=8000)