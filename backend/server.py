#!/usr/bin/env python3
"""Small standard-library JSON API for the Binge+ demo."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
CATALOGUE=[{"id":"orbit","title":"Beyond the Orbit","type":"Series","genre":"Sci-Fi","year":2026},{"id":"monsoon","title":"Monsoon Letters","type":"Movie","genre":"Drama","year":2025},{"id":"wild","title":"Wild Earth","type":"Series","genre":"Nature","year":2026},{"id":"midnight","title":"Midnight Run","type":"Movie","genre":"Thriller","year":2024}]
class Handler(BaseHTTPRequestHandler):
 def send_json(self,status,payload):
  data=json.dumps(payload).encode();self.send_response(status);self.send_header("Content-Type","application/json; charset=utf-8");self.send_header("Content-Length",str(len(data)));self.send_header("Access-Control-Allow-Origin","*");self.end_headers();self.wfile.write(data)
 def do_GET(self):
  if self.path=="/health":return self.send_json(200,{"status":"ok","service":"binge-plus-api"})
  if self.path=="/api/catalogue":return self.send_json(200,{"items":CATALOGUE})
  if self.path=="/api/categories":return self.send_json(200,{"items":sorted({x["genre"] for x in CATALOGUE})})
  return self.send_json(404,{"error":"not_found","message":"Endpoint not found"})
 def log_message(self,fmt,*args):print("%s - %s"%(self.address_string(),fmt%args))
if __name__=="__main__":
 print("Binge+ API listening on http://127.0.0.1:8000");ThreadingHTTPServer(("127.0.0.1",8000),Handler).serve_forever()
