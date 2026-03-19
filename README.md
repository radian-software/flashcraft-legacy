# FlashCraft

Ephemeral multi-map, modding-friendly self-hosted Minecraft server
technology stack.

(Barely started. Replaced by
<https://github.com/radian-software/flashcraft>, although note that
project is also unfinished.)

## Design goal

The purpose of FlashCraft is to host a low-traffic Minecraft server
which does not always need to be online, using the low uptime
requirement to reduce hosting costs. A secondary goal is to make it
fast and easy to switch between different maps and Minecraft versions
on your server.

You can also use FlashCraft for an always-online server, and still
benefit from the friendly UI for administrative management.

## Architecture

FlashCraft consists of three components:

* Control server
* Map server
* Data storage

These components can each be hosted on various cloud platforms or on
local hardware.

The control server is a low-resource, always-on component that serves
a UI that allows you to turn the server on and off, switch between
different Minecraft maps and versions, and perform other
administrative actions. The

The map server is an ephemeral component that can be dynamically
provisioned and then terminated as needed to save on costs. It runs
the actual Minecraft Java server with your map, and it is what clients
connect to. As a convenience, the control server proxies traffic to
the control server, meaning the map server does not need to have a
static IP address or DNS name. You can also arrange for the map server
to have a static address, or for it to be run on the same hardware as
the control server, in which case you can connect directly for lower
latency.

The data storage is long-term persistent object or block storage for
your maps, which is where the map server loads from when starting and
where the map server saves to when shutting down. Preferences for the
control server are also stored here.

## Supported configurations

There are various ways you can run FlashCraft, depending on your
requirements, budget, and preferred technologies.

### Control server

The control server is an HTTP server written in Python which you can
run on any internet-exposed server, including:

* Railway (should be well under the $5/month free credit)
* Fly.io (should fit within the free tier)
* Your own hardware with a static IP address

You can install the control server as a Python package from PyPI, and
arrange for it to be run by systemd or a similar supervisor in your
container runtime or hardware.

You can also download and run the control server as an image from
Docker Hub, and expose the appropriate ports to your environment. If
running in a cloud environment that expects a Dockerfile, you can
simply derive from the control server Docker Hub image in your
Dockerfile.

You can also download a package in Debian format for Debian, Ubuntu,
or other Debian-based Linux distributions, which will arrange for
systemd to run the control server.

### Map server

The map server is invoked on hardware that is provisioned or (fully or
partially) managed by the control server, so deployment of the map
server may or may not require any manual intervention on your part,
depending on your control server configuration. Each plugin includes
documentation about what existing resources need to exist for it to
work.

The control server uses a plugin-based architecture to allow for
plugins that support running the map server in different cloud
environments and configurations. Built-in plugins include:

* Local: Run the map server locally, on the same hardware or container
  runtime as the control server.
* SSH: Run the map server on any persistent remote server that you
  have SSH access to.
* AWS: Provision the map server as an on-demand EC2 instance when
  requested, attaching an existing Elastic IP if configured.

You can use one of the built-in plugins or add your own by formatting
it as an additional Python package.

### Data storage

Like the map server, the data storage backend is managed by the
control server and configured using a plugin-based architecture.
Built-in plugins include:

* Local: Store maps on the local filesystem.
* SSH: Store maps on the filesystem of a remote server that you have
  SSH access to.
* S3: Store maps on any S3-compatible object store, such as Amazon S3
  or Backblaze B2.

As with the map server plugins, you can add your own data storage
plugin by formatting it as an additional Python package.
