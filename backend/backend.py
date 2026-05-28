import http.server
import json
import redis

class BackendHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            html = '''
            <h1>运维项目 - 双机高可用架构</h1>
            <ul>
                <li>Nginx 反向代理 ✅</li>
                <li>Redis 缓存 ✅</li>
                <li>MySQL 主从复制 ✅</li>
            </ul>
            <p><a href="/cache">测试 Redis 缓存</a></p>
            '''
            self.wfile.write(html.encode())
        elif self.path == '/cache':
            try:
                r = redis.Redis(host='redis', port=6379, decode_responses=True)
                count = r.get('visit_count')
                if count is None:
                    count = 1
                    r.set('visit_count', count)
                else:
                    count = int(count) + 1
                    r.set('visit_count', count)
                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.end_headers()
                html = f'<h1>Redis 缓存测试</h1><p>页面访问次数: {count}</p>'
                self.wfile.write(html.encode())
            except Exception as e:
                self.send_response(500)
                self.end_headers()
                self.wfile.write(str(e).encode())

PORT = 8080
http.server.HTTPServer(('', PORT), BackendHandler).serve_forever()
