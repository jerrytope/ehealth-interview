import json
import time
from datetime import datetime
from pathlib import Path

class LoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.log_dir = Path('logs')
        self.log_dir.mkdir(exist_ok=True)

    def __call__(self, request):
        # Start time
        start_time = time.time()
        
        # Process request
        response = self.get_response(request)
        
        # End time and duration
        end_time = time.time()
        duration = end_time - start_time

        # getting the log data
        log_data = {
            'timestamp': datetime.now().isoformat(),
            'user': str(request.user) if request.user.is_authenticated else 'Anonymous',
            'method': request.method,
            'path': request.path,
            'query_params': dict(request.GET),
            'status_code': response.status_code,
            'start_time': start_time,
            'end_time': end_time,
            'duration': duration,
            'user_agent': request.META.get('HTTP_USER_AGENT', ''),
        }

       
        self.write_log(log_data)

        return response

    def write_log(self, log_data):
        log_file = self.log_dir / 'api_requests.json'
        try:
            with open(log_file, 'a') as f:
                f.write(json.dumps(log_data) + '\n')
        except Exception as e:
            # Fallback logging if JSON fails
            with open(self.log_dir / 'api_requests_fallback.log', 'a') as f:
                f.write(f"{log_data['timestamp']} - {log_data['user']} - {log_data['method']} {log_data['path']} - {log_data['status_code']} - {log_data['duration']:.4f}s\n")