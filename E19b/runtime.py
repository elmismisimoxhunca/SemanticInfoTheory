"""Local-only precision, software and device provenance. Never manages workloads."""
import os
import platform
import subprocess
import sys
import torch
from common import CONFIG, ROOT, sha


def configure():
    if any(os.environ.get(name) not in (None,'0') for name in ['NVIDIA_TF32_OVERRIDE','TORCH_ALLOW_TF32_CUBLAS_OVERRIDE']):
        raise RuntimeError('Environment may force TF32 contrary to frozen precision')
    torch.set_num_threads(CONFIG['runtime']['threads'])
    torch.set_float32_matmul_precision('highest')
    torch.backends.cuda.matmul.allow_tf32=False
    torch.backends.cudnn.allow_tf32=False
    torch.backends.cudnn.benchmark=False
    # FP32 accumulation for reduced-precision GEMMs.
    torch.backends.cuda.matmul.allow_bf16_reduced_precision_reduction=False
    torch.backends.cuda.matmul.allow_fp16_reduced_precision_reduction=False


def smi(fields):
    out=subprocess.check_output(['nvidia-smi','--query-gpu='+','.join(fields),'--format=csv,noheader,nounits'],text=True)
    rows=[row.split(', ') for row in out.strip().splitlines()]
    if len(rows)!=1: raise RuntimeError('Exactly one local GPU required')
    return dict(zip(fields,rows[0]))


def competing_compute(include_self=False):
    out=subprocess.check_output(['nvidia-smi','--query-compute-apps=pid','--format=csv,noheader,nounits'],text=True)
    return [int(p) for p in out.split() if include_self or int(p)!=os.getpid()]


def metadata():
    configure()
    if str(ROOT)!='/home/adaly/projects/SemanticInfoTheory/E19b': raise RuntimeError('Wrong runtime path')
    if platform.node()!=CONFIG['runtime']['host']: raise RuntimeError('Wrong host')
    if os.path.abspath(sys.executable)!=str(ROOT.parent/'.venv/bin/python'): raise RuntimeError('Use existing ../.venv/bin/python exactly')
    # Do not initialize a parent CUDA context before launching the smoke child.
    # NVIDIA native BF16 requires Ampere (compute capability >=8) and CUDA >=11.
    gpu=smi(['uuid','name','driver_version','memory.total','compute_cap'])
    if torch.version.cuda is None or int(torch.version.cuda.split('.')[0])<11 or float(gpu['compute_cap'])<8.0:
        raise RuntimeError('Native CUDA BF16 required')
    if gpu['name']!=CONFIG['runtime']['gpu_name']: raise RuntimeError('Wrong GPU')
    return {'hostname':platform.node(),'gpu':gpu,'python':sys.version,'executable':os.path.abspath(sys.executable),
            'torch':torch.__version__,'cuda':torch.version.cuda,
            # The public cudnn.version() probes device capabilities and initializes
            # CUDA in this PyTorch build. Raw library version getters do not.
            'cudnn':torch._C._cudnn.getVersionInt(),
            'cudnn_runtime':list(torch._C._cudnn.getRuntimeVersion()),
            'cudnn_compile':list(torch._C._cudnn.getCompileVersion()),
            'torch_config':torch.__config__.show(),
            'packages':sorted([d.metadata['Name'],d.version] for d in __import__('importlib.metadata',fromlist=['distributions']).distributions()),
            'precision':CONFIG['runtime'], 'bf16_reduced_precision_reduction':False,
            'fp16_reduced_precision_reduction':False, 'matmul_precision':torch.get_float32_matmul_precision(),
            'cudnn_benchmark':False, 'cuda_visible_devices':os.environ.get('CUDA_VISIBLE_DEVICES'),
            'import_and_execution_environment':{name:os.environ.get(name) for name in
                ['PYTHONPATH','PYTHONHOME','PYTHONHASHSEED','LD_LIBRARY_PATH','LD_PRELOAD',
                 'CUDA_DEVICE_ORDER','CUBLAS_WORKSPACE_CONFIG','NVIDIA_TF32_OVERRIDE',
                 'TORCH_ALLOW_TF32_CUBLAS_OVERRIDE','OMP_NUM_THREADS','MKL_NUM_THREADS']},
            'effective_flags':{'matmul_tf32':torch.backends.cuda.matmul.allow_tf32,
                               'cudnn_tf32':torch.backends.cudnn.allow_tf32,
                               'threads':torch.get_num_threads(),'interop_threads':torch.get_num_interop_threads()},
            'python_binary_sha256':sha(sys.executable)}


def resources():
    others=competing_compute()
    if others: raise RuntimeError('Competing compute detected; not touching workloads')
    row=smi(['memory.free','memory.used','utilization.gpu'])
    return {'free_bytes':int(row['memory.free'])*1024**2, 'used_bytes':int(row['memory.used'])*1024**2,
            'gpu_utilization':int(row['utilization.gpu']), 'competing_compute':others}
