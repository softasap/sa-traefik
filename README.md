sa-traefik
===========

Deploys a [traefik](https://traefik.io) v2/v3 reverse-proxy stack as docker
compose services, reproducing the de-facto `traefik-apps` deployment layout:

```
{{ traefik_install_dir }}            # /opt/traefik by default
├── compose.yml                      # traefik + whoami + dockhand services
├── Makefile                         # up/down/restart/logs/update-certs
├── fiksim                           # CLI: map fqdn -> host.docker.internal:<port>
├── traefikctl.py                    # CLI: inspect routers/backends via the API
├── traefik_conf/                    # watched by the file provider
│   ├── traefik.yml                  # static config (entrypoints, providers, resolvers)
│   └── certificates.yml             # fixed-certificate TLS form (when configured)
└── traefik_certs/                   # acme.json (0600) + fixed certificates
```

Only containers attached to the `traefik-public` docker network are served
(public/private isolation). The file provider watches `traefik_conf/`, so
dynamic config dropped there (e.g. via `fiksim add fqdn port`) hot-reloads
without a restart.

Supported platforms: Ubuntu (jammy, noble), Debian (bookworm, trixie).

## TLS forms

The role provisions traefik in both forms:

1. **Let's Encrypt** — `traefik_use_letsencrypt: true` renders the `le`
   certificatesResolver (httpChallenge on the web entrypoint) and companion
   routers gain `tls.certresolver=le`:

```YAML
roles:
  - role: softasap.sa_traefik
    vars:
      traefik_use_letsencrypt: true
      traefik_acme_email: admin@example.org
      traefik_domain: example.org
```

2. **Fixed certificates** — point the default certificate at files inside
   `traefik_certs/` (mounted at `/etc/traefik/certs` in the container):

```YAML
roles:
  - role: softasap.sa_traefik
    vars:
      traefik_domain: fiks.im
      traefik_default_cert_fullchain: /etc/traefik/certs/fiksim_fullchain.pem
      traefik_default_cert_key: /etc/traefik/certs/fiksim_privkey.pem
```

Additional SNI certificates: `traefik_extra_certificates` list of
`{ cert, key }`. The two forms compose: a resolver for public domains and
a fixed wildcard as the default certificate for the rest.

## Testing

QEMU/libvirt molecule matrix (ubuntu2404, debian13) with docker installed via
[softasap.sa_docker](https://galaxy.ansible.com/ui/standalone/roles/softasap/sa_docker/).
The verify step proves the deployment works in the fixed-certificate form
using the fiks.im wildcard certificates retrieved from the latest
[Voronenko/fiks.im release](https://github.com/Voronenko/fiks.im/releases):
stack containers running, `/ping` and the API alive, whoami routed over
http AND https, and the served certificate asserted to be the wildcard.
It also spins up independent PHP portals (php 8.1/8.3/8.5, p4x-boxes shape)
on the `traefik-public` network and asserts each `info.php` serves its own
PHP version on its own domain over http and https.
A docker-based molecule scenario (install-only) runs in CI.

```bash
make molecule-libvirt          # full KVM/QEMU suite
make molecule-libvirt-converge # converge iteration gate
make molecule-docker           # CI-shaped docker scenario
```

Copyright and license
---------------------

Code licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) or the [MIT License] (http://opensource.org/licenses/MIT).

Subscribe for roles updates at [FB] (https://www.facebook.com/SoftAsap/)

Join Gitter channel at [Gitter] (https://gitter.im/softasap/)
