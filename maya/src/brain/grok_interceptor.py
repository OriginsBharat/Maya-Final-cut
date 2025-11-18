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
    # Ensure a new event loop is created for this thread
    asyncio.set_event_loop(asyncio.new_event_loop())
    asyncio.get_event_loop().run_until_complete(start_proxy())

if __name__ == "__main__":
    # This is a simple demonstration of launching the proxy.
    # In the full test, traffic_generator.py will handle this.
    print("Starting the network interception proxy...")
    try:
        asyncio.run(start_proxy())
    except KeyboardInterrupt:
        print("\nProxy shut down.")
