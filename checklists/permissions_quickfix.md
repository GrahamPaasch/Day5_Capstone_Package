# Quick‑Fix Permissions (Host & Devices)

**Linux Host**
```bash
sudo usermod -aG docker,libvirt $(whoami)
newgrp docker
# If using serial/capture:
sudo usermod -aG wireshark,tty,dialout $(whoami)
```

**Cisco IOS**
```
conf t
 ip http server
 ip http secure-server
 restconf
 username student privilege 15 secret 0 CHANGE_ME
 line vty 0 4
  transport input ssh
 snmp-server community public RO
end
write memory
```

**Juniper Junos**
```
set system services ssh
set system services netconf ssh
set system services rest http
set system services web-management https system-generated-certificate
set system login user student class super-user authentication plain-text-password
set snmp community public authorization read-only
commit
```
> Tighten with ACLs in production; these are lab‑friendly defaults.