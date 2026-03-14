import os
import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from dotenv import load_dotenv
from bot.orders import execute_order

# Load environment variables
load_dotenv()

app = typer.Typer(help="Binance Futures Testnet Trading Bot CLI")
console = Console()

@app.command()
def trade(
    symbol: str = typer.Option(None, help="Trading pair symbol (e.g., BTCUSDT)"),
    side: str = typer.Option(None, help="Order side (BUY/SELL)"),
    order_type: str = typer.Option(None, help="Order type (MARKET/LIMIT/STOP_MARKET)"),
    quantity: float = typer.Option(None, help="Order quantity"),
    price: float = typer.Option(None, help="Price (required for LIMIT orders)"),
    stop_price: float = typer.Option(None, help="Stop price (required for STOP_MARKET orders)")
):
    """
    Place an order on Binance Futures Testnet.
    """
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    
    if not api_key or not api_secret:
        console.print("[bold red]Error:[/bold red] BINANCE_API_KEY and BINANCE_API_SECRET must be set in .env file.")
        raise typer.Exit(code=1)

    # Interactive prompts if not provided via CLI arguments
    if symbol is None:
        symbol = typer.prompt("Enter symbol (e.g., BTCUSDT)")
    if side is None:
        side = typer.prompt("Enter side (BUY/SELL)")
    if order_type is None:
        order_type = typer.prompt("Enter order type (MARKET/LIMIT/STOP_MARKET)")
    if quantity is None:
        quantity = typer.prompt("Enter quantity", type=float)

    # Prompt for price if LIMIT and not provided
    if order_type.upper() == "LIMIT" and price is None:
        price = typer.prompt("Enter price for LIMIT order", type=float)
        
    # Prompt for stop price if STOP_MARKET and not provided
    if order_type.upper() == "STOP_MARKET" and stop_price is None:
        stop_price = typer.prompt("Enter stop price for STOP_MARKET order", type=float)

    console.print(Panel.fit(
        f"[bold cyan]Order Summary[/bold cyan]\n"
        f"Symbol: {symbol.upper()}\n"
        f"Side: {side.upper()}\n"
        f"Type: {order_type.upper()}\n"
        f"Quantity: {quantity}\n"
        f"Price: {price if price else 'N/A'}\n"
        f"Stop Price: {stop_price if stop_price else 'N/A'}",
        title="Request"
    ))

    confirm = typer.confirm("Do you want to place this order?")
    if not confirm:
        console.print("[yellow]Order cancelled by user.[/yellow]")
        raise typer.Exit()

    try:
        with console.status("[bold green]Placing order...[/bold green]"):
            response = execute_order(
                api_key=api_key,
                api_secret=api_secret,
                symbol=symbol,
                side=side,
                order_type=order_type,
                quantity=quantity,
                price=price,
                stop_price=stop_price
            )
        
        table = Table(title="Order Response Details")
        table.add_column("Field", style="cyan")
        table.add_column("Value", style="magenta")
        
        table.add_row("Order ID", str(response.get("orderId", "N/A")))
        table.add_row("Status", str(response.get("status", "N/A")))
        table.add_row("Executed Qty", str(response.get("executedQty", "N/A")))
        table.add_row("Avg Price", str(response.get("avgPrice", "N/A")))
        
        console.print(table)
        console.print("[bold green]✔ Order placed successfully![/bold green]")
        
    except Exception as e:
        console.print(f"[bold red]✘ Failed to place order:[/bold red] {e}")
        raise typer.Exit(code=1)

if __name__ == "__main__":
    app()
