odoo.define('biztech_website_product_tags.custom_js', function(require) {
    'use strict';

    var ajax = require('web.ajax');

    function getQueryStringValue(key) {
        return decodeURIComponent(window.location.search.replace(new RegExp("^(?:.*[&\\?]" + encodeURIComponent(key).replace(/[\.\+\*]/g, "\\$&") + "(?:\\=([^&]*))?)?.*$", "i"), "$1"));
    }

    $(document).ready(function($) {
        //attribute remove code
        $("a#clear").on('click', function() {
            var url = window.location.href;
            var lival;
            var tags_substring = window.location.search.substring(1);
            if (url.match(/tag/g)) {
                var qs_tag_value = getQueryStringValue('tag');
                var win_tags_substring = tags_substring.replace('tag=' + qs_tag_value +'&', '');
                var win_tag_href_range = window.location.href.replace(tags_substring, win_tags_substring);
                url = win_tag_href_range
            }
            lival = $(this).closest("label").attr('id');
            ajax.jsonRpc("/website_product_tags/removeattribute", 'call', {
                'attr_remove': lival
            }).then(function(data) {
                if (data = true) {
                    window.location.href = url;
                }
            })
        });
    });
});