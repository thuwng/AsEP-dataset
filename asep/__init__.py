import torch as _torch

if not getattr(_torch, "_asep_load_patched", False):
    _asep_orig_load = _torch.load

    def _asep_load(*args, **kwargs):
        kwargs.setdefault("weights_only", False)
        return _asep_orig_load(*args, **kwargs)

    _torch.load = _asep_load
    _torch._asep_load_patched = True