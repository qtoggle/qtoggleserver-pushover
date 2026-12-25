## About

This is an addon for [qToggleServer](https://github.com/qtoggle/qtoggleserver).

It provides push notifications for qToggleServer via [Pushover](https://pushover.net/).


## Install

Install the `qtoggleserver-pushover` package as shown in
[Add-ons](https://github.com/qtoggle/qtoggleserver/wiki/Add-ons#installation), then restart qToggleServer.


## Usage

You'll need an account on [Pushover](https://pushover.net/) and two keys:

 * The _User Key_ is on their home page. You can use the keys of several users, to notify all of them.
 * The _API Key_ belongs to a Pushover application, which you can register [here](https://pushover.net/apps/build).

In qToggleServer, open _Event Handlers_, choose _Add Event Handler_ and pick _Pushover Notifications_ as the driver. The
form describes each field. Set a filter, unless you want a notification for every event.

See [Event Handlers](https://github.com/qtoggle/qtoggleserver/wiki/Event-Handlers) for more about filters, and
[Template Notifications](https://github.com/qtoggle/qtoggleserver/wiki/Template-Notifications) for writing your own
messages. The names of the available sounds are on [Pushover Sounds](https://pushover.net/api#sounds).
