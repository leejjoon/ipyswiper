define(['@jupyter-widgets/base', 'swiper/swiper-bundle.css'], function(widgets) {
    'use strict';

    var SwiperView = widgets.DOMWidgetView.extend({
        render: function() {
            this.el.style.height = this.model.get('container_height') + 'px';
            if (this.model.get('container_max_width')) {
                this.el.style.maxWidth = this.model.get('container_max_width') + 'px';
            }

            var images = this.model.get('images');
            var main_swiper_slides = images.map(function(item) {
                return '<div class="swiper-slide"><img src="' + item.image + '" alt="' + item.label + '"></div>';
            }).join('');

            var thumbs_swiper_slides = images.map(function(item) {
                return '<div class="swiper-slide"><div class="thumb-image"><img src="' + item.image + '" alt="' + item.label + '"></div></div>';
            }).join('');

            this.el.innerHTML = `
                <div class="gallery-container" tabindex="0">
                    <div class="gallery-content">
                        <div class="swiper main-swiper">
                            <div class="swiper-wrapper">${main_swiper_slides}</div>
                            <div class="swiper-button-next"></div>
                            <div class="swiper-button-prev"></div>
                        </div>
                    </div>
                    <div class="thumbnail-panel" style="width: ${this.model.get('thumbnail_panel_width')}px">
                        <div class="swiper thumbs-swiper">
                            <div class="swiper-wrapper">${thumbs_swiper_slides}</div>
                            <div class="swiper-scrollbar"></div>
                        </div>
                    </div>
                </div>
            `;

            var thumbsSwiper = new Swiper(this.el.querySelector('.thumbs-swiper'), {
                direction: 'vertical',
                slidesPerView: this.model.get('thumbnails_per_view'),
                spaceBetween: 10,
                freeMode: true,
                watchSlidesProgress: true,
                mousewheel: true,
                scrollbar: {
                    el: this.el.querySelector('.swiper-scrollbar'),
                    draggable: true,
                },
            });

            var mainSwiper = new Swiper(this.el.querySelector('.main-swiper'), {
                effect: this.model.get('transition_effect'),
                speed: this.model.get('transition_speed'),
                spaceBetween: 10,
                navigation: {
                    nextEl: this.el.querySelector('.swiper-button-next'),
                    prevEl: this.el.querySelector('.swiper-button-prev'),
                },
                thumbs: {
                    swiper: thumbsSwiper,
                },
            });

            this.mainSwiper = mainSwiper;

            mainSwiper.on('slideChange', () => {
                this.model.set('selected_index', mainSwiper.activeIndex);
                this.touch();
            });

            this.model.on('change:selected_index', () => {
                var new_index = this.model.get('selected_index');
                if (new_index != this.mainSwiper.activeIndex) {
                    this.mainSwiper.slideTo(new_index);
                }
            }, this);
        },
    });

    return {
        SwiperView: SwiperView
    };
});
