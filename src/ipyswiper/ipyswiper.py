import ipywidgets as widgets
from traitlets import Unicode, CInt, CBool, List, Dict
from ._version import __version__
from ipywidgets.embed import embed_minimal_html

@widgets.register
class Swiper(widgets.DOMWidget):
    _view_name = Unicode('SwiperView').tag(sync=True)
    _model_name = Unicode('SwiperModel').tag(sync=True)
    _view_module = Unicode('ipyswiper').tag(sync=True)
    _model_module = Unicode('ipyswiper').tag(sync=True)
    _view_module_version = Unicode('^' + __version__).tag(sync=True)
    _model_module_version = Unicode('^' + __version__).tag(sync=True)

    # Widget specific traitlets
    images = List(Dict, help="List of image dictionaries").tag(sync=True)
    selected_index = CInt(0, help="The index of the currently selected image.").tag(sync=True)

    # Swiper options
    transition_speed = CInt(300, help="Transition speed in milliseconds.").tag(sync=True)
    transition_effect = Unicode('slide', help="Transition effect.").tag(sync=True)
    container_height = CInt(600, help="Height of the gallery container in pixels.").tag(sync=True)
    container_max_width = CInt(None, allow_none=True, help="Maximum width of the gallery container in pixels.").tag(sync=True)
    thumbnail_panel_width = CInt(200, help="Width of the thumbnail panel in pixels.").tag(sync=True)
    thumbnails_per_view = CInt(4, help="Number of thumbnails visible at once.").tag(sync=True)
    thumbnail_fit = Unicode('contain', help="How thumbnails should fit.").tag(sync=True)
    show_labels = CBool(True, help="Whether to show image labels.").tag(sync=True)

    def __init__(self, images, **kwargs):
        super().__init__(**kwargs)
        self.images = images

    def save_to_html(self, filepath, title='Swiper Widget'):
        embed_minimal_html(filepath, views=[self], title=title)
