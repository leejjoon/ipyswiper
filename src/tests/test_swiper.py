import pytest
from ipyswiper import Swiper

@pytest.fixture
def sample_images():
    return [
        {'label': 'Image 1', 'image': 'image1.jpg'},
        {'label': 'Image 2', 'image': 'image2.jpg'}
    ]

def test_swiper_initialization(sample_images):
    swiper = Swiper(images=sample_images)
    assert swiper.images == sample_images
    assert swiper.selected_index == 0
    assert swiper.show_labels is True

def test_swiper_custom_options(sample_images):
    swiper = Swiper(
        images=sample_images,
        transition_speed=500,
        transition_effect='fade',
        container_height=800,
        show_labels=False
    )
    assert swiper.transition_speed == 500
    assert swiper.transition_effect == 'fade'
    assert swiper.container_height == 800
    assert swiper.show_labels is False

def test_swiper_selected_index(sample_images):
    swiper = Swiper(images=sample_images)
    assert swiper.selected_index == 0
    swiper.selected_index = 1
    assert swiper.selected_index == 1