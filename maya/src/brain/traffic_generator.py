import requests
import threading
import time
import asyncio
from grok_interceptor import start_proxy

def run_proxy_in_thread():
    """Runs the asyncio event loop for the proxy in a separate thread."""
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(start_proxy())

def generate_traffic(url, proxy_address):
    """
    Sends an HTTP GET request to a URL through a specified proxy.
    """
    proxies = {
        "http": proxy_address,
        "https": proxy_address,
    }

    print(f"\n--- Sending request to {url} via proxy {proxy_address} ---")
    try:
        response = requests.get(url, proxies=proxies, verify=False)
        print(f"--- Response Received ---")
        print(f"Status Code: {response.status_code}")
    except requests.exceptions.ProxyError as e:
        print("\n--- ERROR: Could not connect to the proxy. ---")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    # --- Traffic Generation Test ---

    # 1. Start the proxy in the background
    print("Starting the network interception proxy in a background thread...")
    proxy_thread = threading.Thread(target=run_proxy_in_thread, daemon=True)
    proxy_thread.start()
    time.sleep(5) # Give the proxy a moment to initialize

    # 2. Define the target and proxy
    target_url = "https://x.com"
    proxy = "http://127.0.0.1:8080"

    # 3. Send the request through the proxy
    generate_traffic(target_url, proxy)

    print("\n--- Traffic Generation Complete ---")
    print("Check the console output for logs from the '[Grok Interceptor]'.")
    print("This confirms we can successfully route and capture traffic.")

    # The script will now exit, and the daemon thread will be terminated.
