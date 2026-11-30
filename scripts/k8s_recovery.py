"""The crash-recovery checks of scripts/recovery.py, against the stack on Kubernetes (deploy/k8s).

Expects the API port-forwarded to API_URL (default http://127.0.0.1:8000) and kubectl pointed at the cluster.
Pods are killed or scaled to zero; Conductor must keep the work and finish it when workers return."""
import subprocess
import time
from smoke import client, start, wait

NS='orchestra-ai'


def kubectl(*args):
    return subprocess.run(['kubectl','-n',NS,*args],check=True,capture_output=True,text=True).stdout


def rollout(name):
    kubectl('rollout','status',f'deployment/{name}','--timeout=300s')


def api_back(timeout=180):
    """The port-forward survives pod restarts only when the API pod itself is untouched; wait for answers."""
    until=time.monotonic()+timeout
    while time.monotonic()<until:
        try:
            if client.get('/api/executions',params={'status':'COMPLETED'}).status_code==200: return
        except Exception: pass
        time.sleep(2)
    raise AssertionError('API did not answer')


if __name__=='__main__':
    kubectl('scale','deployment/workers','--replicas=0')
    kubectl('wait','--for=delete','pod','-l','app=workers','--timeout=120s')
    try:
        wid=start()
        assert client.get('/api/executions/'+wid).json()['status']=='RUNNING'
        print('PASS queued durably while no worker pod was running:',wid,flush=True)
    finally:
        kubectl('scale','deployment/workers','--replicas=1')
    rollout('workers')
    wait(wid,'COMPLETED',timeout=180)
    print('PASS workflow finished after the workers came back',flush=True)

    active=start(delay=20)
    for _ in range(120):
        data=client.get('/api/executions/'+active).json()
        if any(t['referenceTaskName']=='analyze' and t['status']=='IN_PROGRESS' for t in data['tasks']): break
        time.sleep(.5)
    else: raise AssertionError('Analysis did not start')
    kubectl('delete','pod','-l','app=workers','--grace-period=0','--force','--wait=false')
    recovered=wait(active,'COMPLETED',timeout=240)
    assert any(t['retryCount']>0 for t in recovered['tasks']), recovered['tasks']
    print('PASS worker pod killed mid-task; Conductor retried it and the workflow completed',flush=True)

    kubectl('delete','pod','-l','app=conductor','--wait=false')
    rollout('conductor')
    api_back()
    assert client.get('/api/executions/'+wid).json()['status']=='COMPLETED'
    print('PASS completed history survived a Conductor pod restart',flush=True)
