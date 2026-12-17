import subprocess, json, sys

def summarize(container):
    state = container.get('State', {})
    health = state.get('Health', {}).get('Status', 'none')
    status = state.get('Status', 'unknown')
    return (container.get('Name','').lstrip('/'), status, health, container.get('RestartCount',0), 'CHECK' if status != 'running' or health == 'unhealthy' else 'OK')

def main():
    ids = subprocess.run(['docker','ps','-aq'],check=True,capture_output=True,text=True).stdout.split()
    if not ids:
        print('No containers found')
        return
    result = subprocess.run(['docker','inspect',*ids],check=True,capture_output=True,text=True)
    for data in json.loads(result.stdout):
        print(' | '.join(map(str,summarize(data))))

if __name__ == '__main__':
    try: main()
    except (OSError,subprocess.CalledProcessError,ValueError) as error:
        print(f'Inspect error: {error}',file=sys.stderr)
        sys.exit(2)
