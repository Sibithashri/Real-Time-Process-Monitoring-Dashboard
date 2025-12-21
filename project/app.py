from flask import Flask, jsonify, render_template
import psutil

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/system")
def system_info():
    cpu_usage = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()

    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_info', 'status']):
        try:
            processes.append({
                "pid": proc.info['pid'],
                "name": proc.info['name'],
                "cpu": proc.info['cpu_percent'],
                "memory": round(proc.info['memory_info'].rss / (1024 * 1024), 2),
                "status": proc.info['status']
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    return jsonify({
        "cpu_usage": cpu_usage,
        "memory_usage": memory.percent,
        "process_count": len(processes),
        "processes": processes
    })

if __name__ == "__main__pyht":
    print("Starting Flask server...")
    app.run(host="127.0.0.1", port=5000, debug=True)

