import gzip
import brotli

def decompress_response_content(response):
    respContent = response.read()

    # Trying gzip and brotli because I have seen them both come up in different instances of the same responses (????)
    try:
        respContent = brotli.decompress(respContent)
        print("Data decompressed using brotli.")
    except: 
        try:
            respContent = gzip.decompress(respContent)
            print("Data decompressed using gzip.")
        except:
            print("Decompression failed with both gzip and brotli! Assuming response is raw HTML.")

    # Final decoding/cleanup of any left over whitespace or newlines (which can mess with json.loads() in the future)
    respContent = str(respContent.decode()).strip("\n").strip("\r")
    return respContent