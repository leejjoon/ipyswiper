define(['./ipyswiper'], function(ipyswiper) {
    'use strict';
    window.require.config({
        map: {
            '*': {
                'ipyswiper': 'nbextensions/ipyswiper/ipyswiper',
            }
        }
    });
    return {};
});
