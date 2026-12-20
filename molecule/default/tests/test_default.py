import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_traefik_layout(host):
    compose = host.file('/opt/traefik/compose.yml')
    static_conf = host.file('/opt/traefik/traefik_conf/traefik.yml')

    assert compose.exists
    assert static_conf.exists
    assert "'traefik:'" in compose.content_string
    assert 'providers' in static_conf.content_string


def test_acme_store_permissions(host):
    acme = host.file('/opt/traefik/traefik_certs/acme.json')

    assert acme.exists
    assert acme.mode == 0o600
