from .ipyswiper import Swiper
from ._version import __version__

def _jupyter_labextension_paths():
    return [{
        "src": "labextension",
        "dest": "ipyswiper"
    }]

def _jupyter_nbextension_paths():
    return [{
        'section': 'notebook',
        'src': 'static',
        'dest': 'ipyswiper',
        'require': 'ipyswiper/extension'
    }]
