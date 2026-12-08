#!/bin/sh
# In the VM, as root: run the 3840x2160 virtual display at 200% for every user, then restart the session.
cat > /etc/xdg/monitors.xml <<'XML'
<monitors version="2">
  <configuration>
    <logicalmonitor>
      <x>0</x><y>0</y><scale>2</scale><primary>yes</primary>
      <monitor>
        <monitorspec><connector>Virtual-1</connector><vendor>RHT</vendor><product>QEMU Monitor</product><serial>0x00000000</serial></monitorspec>
        <mode><width>3840</width><height>2160</height><rate>75.000</rate></mode>
      </monitor>
    </logicalmonitor>
  </configuration>
</monitors>
XML
systemctl restart greetd
