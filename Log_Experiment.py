from huffman import compress, decompress
import gzip, math
logs = ''.join(f'2026-10-13T12:{i%60:02d}:00Z {"ERROR" if i%17==0 else "INFO"} service=api status={500 if i%17==0 else 200} request={i:06d}\n' for i in range(1500)).encode()
encoded = compress(logs)
assert decompress(encoded) == logs
k = len(set(logs))
print(dict(original_bytes=len(logs), huffman_bytes=len(encoded), huffman_payload_bytes=len(encoded)-14-2*k, fixed_payload_bytes=math.ceil(len(logs)*math.ceil(math.log2(k))/8), gzip_bytes=len(gzip.compress(logs,mtime=0)), round_trip_ok=True))
