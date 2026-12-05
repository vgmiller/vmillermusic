'use strict';
(function() {
    function applyCustomClockHours() {
        if (typeof DateTimeShortcuts === 'undefined') {
            return;
        }
        DateTimeShortcuts.clockHours.time = [
            ['2:00 PM', 14],
            ['5:00 PM', 17],
            ['6:00 PM', 18],
            ['7:00 PM', 19],
            ['7:30 PM', 19.5],
            ['8:00 PM', 20]
        ];
    }

    if (document.readyState === 'complete' || document.readyState === 'interactive') {
        applyCustomClockHours();
    } else {
        document.addEventListener('DOMContentLoaded', applyCustomClockHours);
    }
})();
