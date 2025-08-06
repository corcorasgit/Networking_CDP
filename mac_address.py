arp = '''
Internet  205.190.130.111         6   705a.0fa4.adaf  ARPA   GigabitEthernet0/0.75
Internet  205.190.130.112         4   705a.0fa4.9dfb  ARPA   GigabitEthernet0/0.75
Internet  205.190.130.113        34   705a.0f14.ed6c  ARPA   GigabitEthernet0/0.75
Internet  205.190.130.115         1   3c52.8225.14d9  ARPA   GigabitEthernet0/0.75
Internet  205.190.130.123       128   881d.fc95.e3c1  ARPA   GigabitEthernet0/0.75
Internet  205.190.130.124         -   881d.fca4.d9a0  ARPA   GigabitEthernet0/0.75
Internet  205.190.130.125        11   881d.fce3.c770  ARPA   GigabitEthernet0/0.75
Internet  206.22.191.118          -   881d.fca4.d9a0  ARPA   GigabitEthernet0/0.100
Internet  206.22.191.123         10   881d.fce3.c770  ARPA   GigabitEthernet0/0.100
Internet  206.88.19.62            -   40b5.c18e.9fd8  ARPA   Vlan75
'''

import netaddr

mac = netaddr.EUI('881d.fce3.c770')
oui = mac.oui
vendor = oui.registration().org

import netaddr
def macaddr(address):
    #macaddr('881d.fce3.c770') --> 'Cisco Systems, Inc'
    #mymac = macaddr('40b5.c18e.9fd8') --> 'vendor_not_found'
    not_found = "vendor_not_found"
    try:
        mac = netaddr.EUI(address)
        vendor = mac.oui.registration().org
        return vendor
    except:
        return not_found

        


mymac = macaddr('881d.fce3.c770')
print(mymac)
mymac = macaddr('40b5.c18e.9fd8')
print(mymac)
