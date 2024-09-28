#import multiprocessing

bind = "0.0.0.0:5052"
workers = 5 
#multiprocessing.cpu_count() * 2 + 1

#worker_class = 'sync'
#worker_class = 'gevent'
#worker_connections = 1000

timeout = 600
keepalive = 2
max_requests = 1000

accesslog = "access.log"
errorlog = "error.log"