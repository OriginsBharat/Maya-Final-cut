from mitmproxy import http, options
from mitmproxy.tools.dump import DumpMaster
import asyncio
import threading
import time

class GrokInterceptor:
    """
    A mitmproxy addon to intercept and analyze traffic related to Grok.
    In this foundational script, it logs detected requests to the console.
    """
    def request(self, flow: http.HTTPFlow) -> None:
        """
        Called when a client request is received. We look for hosts related
        to X/Twitter, where Grok is hosted.
        """
        if "x.com" in flow.request.pretty_host or "twitter.com" in flow.request.pretty_host:
            print(f"[Grok Interceptor] Request >> Host: {flow.request.pretty_host}, URL: {flow.request.url}")

    def response(self, flow: http.HTTPFlow) -> None:
        """
        Called when a server response is received.
        """
        if "x.com" in flow.request.pretty_host or "twitter.com" in flow.request.pretty_host:
            print(f"[Grok Interceptor] Response << Host: {flow.request.pretty_host}, Status: {flow.response.status_code}")

async def start_proxy():
    """
    Configures and starts the mitmproxy DumpMaster with our custom addon.
    """
    opts = options.Options(listen_host='127.0.0.1', listen_port=8080)
    master = DumpMaster(opts)
    master.addons.add(GrokInterceptor())

    print("--- Interception Proxy Started on http://127.0.0.1:8080 ---")
    await master.run()

def run_proxy_in_thread():
    """Runs the asyncio event loop in a separate thread."""
    asyncio.run(start_proxy())

if __name__ == "__main__":
    # --- Functional Investigation Tool ---
    # This script launches a network proxy that we can use in the next
    # phase of development to analyze Grok's API calls.

    print("Starting the network interception proxy in the background...")

    # We run the proxy in a separate thread so the main script can continue.
    proxy_thread = threading.Thread(target=run_proxy_in_thread, daemon=True)
    proxy_thread.start()

    print("\nProxy is running. It is now listening for network traffic.")
    print("In a real use case, you would now configure a tool (like a web browser")
    print("or a script using the 'requests' library) to use 'http://127.0.0.1:8080' as its proxy.")
    print("Any traffic sent through the proxy to 'x.com' will be logged above.")

    # Keep the main thread alive for a while to demonstrate.
    try:
        print("\nRunning demonstration for 30 seconds... (Press Ctrl+C to exit early)")
        time.sleep(30)
    except KeyboardInterrupt:
        print("\nShutdown signal received.")

    print("\n--- Demonstration complete. ---")
    print("This script has successfully launched a functional proxy for our investigation.")
    print("This 'LEGO block' is now ready for the next step: routing traffic through it to capture API calls.")
