"""Gunicorn server configuration"""

bind = "0.0.0.0:5000"
backlog = 2048

workers = 2
worker_class = "sync"
worker_connections = 1000
timeout = 300
keepalive = 2

max_requests = 0
max_requests_jitter = 10

preload_app = False

loglevel = 'info'
accesslog = '-'
errorlog = '-'
access_log_format = '%(h)s %(l)s %(u)s %(t)s "%(r)s" %(s)s %(b)s "%(f)s" "%(a)s" %(D)s'

capture_output = True

proc_name = 'thai-english-app'

daemon = False
pidfile = '/tmp/gunicorn.pid'
user = None
group = None
tmp_upload_dir = None

worker_tmp_dir = '/dev/shm'
graceful_timeout = 60
worker_proc_start_timeout = 120

limit_request_line = 4096
limit_request_fields = 100
limit_request_field_size = 8192

