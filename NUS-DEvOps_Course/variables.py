import psutil

def get_high_memory_apps(limit=5):
    processes = []
    
    # Iterate over all running processes
    for proc in psutil.process_iter(['pid', 'name', 'memory_info']):
        try:
            # rss is Resident Set Size (physical memory used)
            memory_usage = proc.info['memory_info'].rss / (1024 * 1024)  # Convert to MB
            processes.append({
                'pid': proc.info['pid'],
                'name': proc.info['name'],
                'memory_mb': memory_usage
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            # Skip processes that closed or require admin privileges
            pass

    # Sort processes by memory usage in descending order
    processes.sort(key=lambda x: x['memory_mb'], reverse=True)
    
    return processes[:limit]

# Display the results
print(f"{'PID':<10} {'Process Name':<25} {'Memory (MB)':<15}")
print("-" * 50)
for app in get_high_memory_apps():
    print(f"{app['pid']:<10} {app['name']:<25} {app['memory_mb']:>10.2f} MB")