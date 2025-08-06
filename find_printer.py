device = """
-------------------------
Device ID: s2-76037711.nis.cdk.com
Entry address(es): 
  IP address: 206.88.19.58
Platform: cisco WS-C2960+48PST-L,  Capabilities: Switch IGMP 
Interface: GigabitEthernet0/4,  Port ID (outgoing port): GigabitEthernet0/3
Holdtime : 145 sec

Version :
Cisco IOS Software, C2960 Software (C2960-LANBASEK9-M), Version 15.2(7)E3, RELEASE SOFTWARE (fc3)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2020 by Cisco Systems, Inc.
Compiled Sun 06-Sep-20 13:43 by prod_rel_team

advertisement version: 2
VTP Management Domain: ''
Native VLAN: 1
Duplex: full
Management address(es): 
  IP address: 206.88.19.58

-------------------------
"""

device2 = """
Device ID: s2-76037711.nis.cdk.com,
Entry address(es):   IP address: 206.88.19.58,
Platform: cisco WS-C2960+48PST-L,  Capabilities: Switch IGMP 
Interface: GigabitEthernet0/4,
Port ID (outgoing port): GigabitEthernet0/3,
Holdtime : 145 sec,
VTP Management Domain: '',
Native VLAN: 1,
Duplex: full,
Management address(es):   IP address: 206.88.19.58
"""



'''
s1-76037711#sho run  | in hostname
hostname s1-76037711
s1-76037711#'''

h = "hostname s1-76037711"
hostname = h.split()
hostname = hostname[1]

#s1-76037711#sho run | in ip domain-name
d = """
ip domain-name nis.cdk.com"""
domain = d.split()
domain = domain[2]

device3 = """
s1-76037711#sho cdp neighbors detail 
-------------------------
Device ID: s5.collierville-frd.landers.landersford1
Entry address(es): 
  IP address: 206.88.19.56
Platform: cisco WS-C2960+48PST-L,  Capabilities: Switch IGMP 
Interface: GigabitEthernet0/2,  Port ID (outgoing port): GigabitEthernet0/1
Holdtime : 169 sec

Version :
Cisco IOS Software, C2960 Software (C2960-LANBASEK9-M), Version 15.2(7)E3, RELEASE SOFTWARE (fc3)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2020 by Cisco Systems, Inc.
Compiled Sun 06-Sep-20 13:43 by prod_rel_team

advertisement version: 2
VTP Management Domain: ''
Native VLAN: 1
Duplex: full
Management address(es): 
  IP address: 206.88.19.56

-------------------------
Device ID: r2-76037711.nis.cdk.com
Entry address(es): 
  IP address: 71.16.25.13
Platform: Cisco CISCO2911/K9,  Capabilities: Router Source-Route-Bridge Switch 
Interface: FastEthernet0/47,  Port ID (outgoing port): GigabitEthernet0/0
Holdtime : 128 sec

Version :
Cisco IOS Software, C2900 Software (C2900-UNIVERSALK9-M), Version 15.6(3)M8, RELEASE SOFTWARE (fc2)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2020 by Cisco Systems, Inc.
Compiled Thu 26-Mar-20 02:59 by prod_rel_team

advertisement version: 2
VTP Management Domain: ''
Duplex: full
Management address(es): 
  IP address: 71.16.25.13

-------------------------
Device ID: s2-76037711.nis.cdk.com
Entry address(es): 
  IP address: 206.88.19.58
Platform: cisco WS-C2960+48PST-L,  Capabilities: Switch IGMP 
Interface: GigabitEthernet0/4,  Port ID (outgoing port): GigabitEthernet0/3
Holdtime : 162 sec

Version :
Cisco IOS Software, C2960 Software (C2960-LANBASEK9-M), Version 15.2(7)E3, RELEASE SOFTWARE (fc3)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2020 by Cisco Systems, Inc.
Compiled Sun 06-Sep-20 13:43 by prod_rel_team

advertisement version: 2
VTP Management Domain: ''
Native VLAN: 1
Duplex: full
Management address(es): 
  IP address: 206.88.19.58

-------------------------
Device ID: r1-76037711.nis.cdk.com
Entry address(es): 
  IP address: 206.88.19.61
Platform: Cisco CISCO2911/K9,  Capabilities: Router Source-Route-Bridge Switch 
Interface: FastEthernet0/48,  Port ID (outgoing port): GigabitEthernet0/0
Holdtime : 129 sec

Version :
Cisco IOS Software, C2900 Software (C2900-UNIVERSALK9-M), Version 15.6(3)M8, RELEASE SOFTWARE (fc2)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2020 by Cisco Systems, Inc.
Compiled Thu 26-Mar-20 02:59 by prod_rel_team

advertisement version: 2
VTP Management Domain: ''
Duplex: full
Management address(es): 
  IP address: 206.88.19.61


Total cdp entries displayed : 4
s1-76037711#

"""
lines = device3.splitlines()
pprint(lines)


h = "hostname s1-76037711"
hname = h.split()
hname = hname[1]
#yields s1-76037711
d = "ip domain-name nis.cdk.com"
domain = d.split()
domain = "." + domain[2]
#yields nis.cdk.com,... you want to remove this from fully qualified to plain hostname



mydict ={}
counter = 0
for line in lines:
    words = line.split(":")
    pprint(words)
    
    if "Device ID" in words[0]:
        device = words[1]
        #print("I'm Printing the device now ,..", device)
        device = device.replace(domain, '')
        #print("CLEANED Device ID is,..", device)
    if '  IP address' in words[0]:
        ip = words[1]
        #print("I'm Printing the ip now ,..", ip)
    if 'Platform' in words[0]:
        platform = words[1]
        platform = platform.split(",")
        platform = platform[0]
        print("I'm Printing the platform now ,..", platform)
    if 'Interface' in words[0]:
        lport = words[1]
        lport = lport.split(",")
        lport = lport[0]
        rport = words[2]
        counter = counter + 1
        itemname = "device" + str(counter)
        mydict[itemname] =  {"hostname": device,
                           "ipaddress": ip,
                           "platform": platform,
                           "local_port": lport,
                           "remote_port": rport,
                          }

pprint(mydict)
>>> pprint(mydict)
'''
{'device1': {'hostname': ' s5.collierville-frd.landers.landersford1',
             'ipaddress': ' 206.88.19.56',
             'local_port': ' GigabitEthernet0/2',
             'platform': ' cisco WS-C2960+48PST-L',
             'remote_port': ' GigabitEthernet0/1'},
 'device2': {'hostname': ' r2-76037711',
             'ipaddress': ' 71.16.25.13',
             'local_port': ' FastEthernet0/47',
             'platform': ' Cisco CISCO2911/K9',
             'remote_port': ' GigabitEthernet0/0'},
 'device3': {'hostname': ' s2-76037711',
             'ipaddress': ' 206.88.19.58',
             'local_port': ' GigabitEthernet0/4',
             'platform': ' cisco WS-C2960+48PST-L',
             'remote_port': ' GigabitEthernet0/3'},
 'device4': {'hostname': ' r1-76037711',
             'ipaddress': ' 206.88.19.61',
             'local_port': ' FastEthernet0/48',
             'platform': ' Cisco CISCO2911/K9',
             'remote_port': ' GigabitEthernet0/0'}}'''
import json
jobj = json.dumps(mydict, indent = 4)
print(jobj)
'''
{'device1': {'hostname': ' s5.collierville-frd.landers.landersford1',
             'ipaddress': ' 206.88.19.56',
             'local_port': ' GigabitEthernet0/2',
             'platform': ' cisco WS-C2960+48PST-L',
             'remote_port': ' GigabitEthernet0/1'},
 'device2': {'hostname': ' r2-76037711',
             'ipaddress': ' 71.16.25.13',
             'local_port': ' FastEthernet0/47',
             'platform': ' Cisco CISCO2911/K9',
             'remote_port': ' GigabitEthernet0/0'},
 'device3': {'hostname': ' s2-76037711',
             'ipaddress': ' 206.88.19.58',
             'local_port': ' GigabitEthernet0/4',
             'platform': ' cisco WS-C2960+48PST-L',
             'remote_port': ' GigabitEthernet0/3'},
 'device4': {'hostname': ' r1-76037711',
             'ipaddress': ' 206.88.19.61',
             'local_port': ' FastEthernet0/48',
             'platform': ' Cisco CISCO2911/K9',
             'remote_port': ' GigabitEthernet0/0'}}'''
device_id
    hostname
    ip_address
    platform
    local_port
    remote_port

#-------------------#
print("interface", mydict['device2']['local_port'] + '\n')
print("desc", mydict['device2']['hostname'] + mydict['device2']['platform'].replace("Cisco ",''), mydict['device2']['remote_port'].replace("GigabitEthernet", "G"), mydict['device2']['ipaddress'])
#desc  r2-76037711 CISCO2911/K9  G0/0  71.16.25.13


>>> for p_id, p_info in mydict.items():
...     print(p_id)
...     for key in p_info:
...         print(key, p_info[key])
...
device1
hostname  s5.collierville-frd.landers.landersford1
ipaddress  206.88.19.56
platform  cisco WS-C2960+48PST-L
local_port  GigabitEthernet0/2
remote_port  GigabitEthernet0/1
device2
hostname  r2-76037711
ipaddress  71.16.25.13
platform  Cisco CISCO2911/K9
local_port  FastEthernet0/47
remote_port  GigabitEthernet0/0
device3
hostname  s2-76037711
ipaddress  206.88.19.58
platform  cisco WS-C2960+48PST-L
local_port  GigabitEthernet0/4
remote_port  GigabitEthernet0/3
device4
hostname  r1-76037711
ipaddress  206.88.19.61
platform  Cisco CISCO2911/K9
local_port  FastEthernet0/48
remote_port  GigabitEthernet0/0
>>>


for p_id, p_info in mydict.items():
    print("interface",p_info['local_port'])
    print("desc", p_info['hostname'] + p_info['platform'].replace("Cisco ",''), p_info['remote_port'].replace("GigabitEthernet", "G"), p_info['ipaddress'] + '\n')

cdp = '''
s1.chestersprings-lex.martin#sho cdp n det
-------------------------
Device ID: w1-chestersprings-lex-martin
Entry address(es): 
  IP address: 206.88.166.59
Platform: OE594,  Capabilities: Host 
Interface: GigabitEthernet1/0/4,  Port ID (outgoing port): GigabitEthernet 0/0
Holdtime : 143 sec

Version :
Cisco Wide Area Application Services Software
Copyright (c) 1999-2013 by Cisco Systems, Inc.
Cisco Wide Area Application Services Software  Software Release 5.1.1b (build b5 Mar 19 2013)
Version: oe594-5.1.1b.5



advertisement version: 1
Management address(es): 

-------------------------
Device ID: AP6.salesnorthside
Entry address(es): 
  IP address: 172.30.4.4
  IPv6 address: FE80::6E41:6AFF:FEB8:7B88  (link-local)
Platform: cisco AIR-CAP3602I-A-K9,  Capabilities: Trans-Bridge Source-Route-Bridge IGMP 
Interface: GigabitEthernet1/0/18,  Port ID (outgoing port): GigabitEthernet0
Holdtime : 144 sec

Version :
Cisco IOS Software, C3600 Software (AP3G2-K9W8-M), Version 15.3(3)JC15, RELEASE SOFTWARE (fc1)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2018 by Cisco Systems, Inc.
Compiled Thu 07-Jun-18 16:43 by prod_rel_team

advertisement version: 2
Duplex: full
Power drawn: 15.400 Watts
Power request id: 24580, Power management id: 2
Power request levels are:15400 13000 0 0 0 
Management address(es): 
  IP address: 172.30.4.4

-------------------------
Device ID: s2.chestersprings-lex.martin.wilkielexus
Entry address(es): 
  IP address: 206.88.166.57
Platform: cisco WS-C2960S-48LPD-L,  Capabilities: Switch IGMP 
Interface: GigabitEthernet1/0/2,  Port ID (outgoing port): GigabitEthernet1/0/2
Holdtime : 179 sec

Version :
Cisco IOS Software, C2960S Software (C2960S-UNIVERSALK9-M), Version 12.2(55)SE7, RELEASE SOFTWARE (fc1)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2013 by Cisco Systems, Inc.
Compiled Mon 28-Jan-13 10:28 by prod_rel_team

advertisement version: 2
Protocol Hello:  OUI=0x00000C, Protocol ID=0x0112; payload len=27, value=00000000FFFFFFFF010221FF00000000000044ADD9E16D00FF0000
VTP Management Domain: ''
Native VLAN: 1
Duplex: full
Management address(es): 
  IP address: 206.88.166.57

-------------------------
Device ID: r1.chestersprings-lex.martin.wilkielexus
Entry address(es): 
  IP address: 206.88.166.61
Platform: Cisco CISCO2921/K9,  Capabilities: Router Source-Route-Bridge Switch 
Interface: GigabitEthernet1/0/1,  Port ID (outgoing port): GigabitEthernet0/0
Holdtime : 169 sec

Version :
Cisco IOS Software, C2900 Software (C2900-UNIVERSALK9-M), Version 15.6(3)M8, RELEASE SOFTWARE (fc2)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2020 by Cisco Systems, Inc.
Compiled Thu 26-Mar-20 02:59 by prod_rel_team

advertisement version: 2
VTP Management Domain: ''
Duplex: full
Management address(es): 
  IP address: 206.88.166.61

-------------------------
Device ID: AP3.shopsouthside
Entry address(es): 
  IP address: 172.30.4.6
  IPv6 address: FE80::FA72:EAFF:FEE8:8566  (link-local)
Platform: cisco AIR-CAP3602I-A-K9,  Capabilities: Trans-Bridge Source-Route-Bridge IGMP 
Interface: GigabitEthernet1/0/15,  Port ID (outgoing port): GigabitEthernet0
Holdtime : 129 sec

Version :
Cisco IOS Software, C3600 Software (AP3G2-K9W8-M), Version 15.3(3)JC15, RELEASE SOFTWARE (fc1)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2018 by Cisco Systems, Inc.
Compiled Thu 07-Jun-18 16:43 by prod_rel_team

advertisement version: 2
Duplex: full
Power drawn: 15.400 Watts
Power request id: 49810, Power management id: 2
Power request levels are:15400 13000 0 0 0 
Management address(es): 
  IP address: 172.30.4.6

-------------------------
Device ID: wlc1.chester-lex.martin
Entry address(es): 
  IP address: 206.88.166.54
  IPv6 address: FE80::EEE1:A9FF:FE54:5FC0  (link-local)
Platform: AIR-CT2504-K9,  Capabilities: Host 
Interface: GigabitEthernet1/0/48,  Port ID (outgoing port): GigabitEthernet0/0/1
Holdtime : 145 sec

Version :
Manufacturer's Name: Cisco Systems Inc.  Product Name: Cisco Controller  Product Version: 8.2.170.0  RTOS Version: Erro  Bootloader Version: 1.0.16  Build Type: DATA + WPS

advertisement version: 2
Duplex: full
Management address(es): 

-------------------------
Device ID: AP1.parts
Entry address(es): 
  IP address: 172.30.4.1
  IPv6 address: FE80::6E41:6AFF:FEB8:784A  (link-local)
Platform: cisco AIR-CAP3602I-A-K9,  Capabilities: Trans-Bridge Source-Route-Bridge IGMP 
Interface: GigabitEthernet1/0/13,  Port ID (outgoing port): GigabitEthernet0
Holdtime : 137 sec

Version :
Cisco IOS Software, C3600 Software (AP3G2-K9W8-M), Version 15.3(3)JC15, RELEASE SOFTWARE (fc1)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2018 by Cisco Systems, Inc.
Compiled Thu 07-Jun-18 16:43 by prod_rel_team

advertisement version: 2
Duplex: full
Power drawn: 15.400 Watts
Power request id: 1117, Power management id: 2
Power request levels are:15400 13000 0 0 0 
Management address(es): 
  IP address: 172.30.4.1

-------------------------
Device ID: AP4.hallwayitroom
Entry address(es): 
  IP address: 172.30.4.5
  IPv6 address: FE80::FA72:EAFF:FEE8:7956  (link-local)
Platform: cisco AIR-CAP3602I-A-K9,  Capabilities: Trans-Bridge Source-Route-Bridge IGMP 
Interface: GigabitEthernet1/0/16,  Port ID (outgoing port): GigabitEthernet0
Holdtime : 148 sec

Version :
Cisco IOS Software, C3600 Software (AP3G2-K9W8-M), Version 15.3(3)JC15, RELEASE SOFTWARE (fc1)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2018 by Cisco Systems, Inc.
Compiled Thu 07-Jun-18 16:43 by prod_rel_team

advertisement version: 2
Duplex: full
Power drawn: 15.400 Watts
Power request id: 12861, Power management id: 2
Power request levels are:15400 13000 0 0 0 
Management address(es): 
  IP address: 172.30.4.5

-------------------------
Device ID: AP5.servicelane
Entry address(es): 
  IP address: 172.30.4.3
  IPv6 address: FE80::FA72:EAFF:FE60:7E3A  (link-local)
Platform: cisco AIR-CAP3602I-A-K9,  Capabilities: Trans-Bridge Source-Route-Bridge IGMP 
Interface: GigabitEthernet1/0/17,  Port ID (outgoing port): GigabitEthernet0
Holdtime : 152 sec

Version :
Cisco IOS Software, C3600 Software (AP3G2-K9W8-M), Version 15.3(3)JC15, RELEASE SOFTWARE (fc1)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2018 by Cisco Systems, Inc.
Compiled Thu 07-Jun-18 16:43 by prod_rel_team

advertisement version: 2
Duplex: full
Power drawn: 15.400 Watts
Power request id: 29233, Power management id: 2
Power request levels are:15400 13000 0 0 0 
Management address(es): 
  IP address: 172.30.4.3

-------------------------
Device ID: AP2.shopnorthside
Entry address(es): 
  IP address: 172.30.4.2
  IPv6 address: FE80::FA72:EAFF:FE60:7DD0  (link-local)
Platform: cisco AIR-CAP3602I-A-K9,  Capabilities: Trans-Bridge Source-Route-Bridge IGMP 
Interface: GigabitEthernet1/0/14,  Port ID (outgoing port): GigabitEthernet0
Holdtime : 129 sec

Version :
Cisco IOS Software, C3600 Software (AP3G2-K9W8-M), Version 15.3(3)JC15, RELEASE SOFTWARE (fc1)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2018 by Cisco Systems, Inc.
Compiled Thu 07-Jun-18 16:43 by prod_rel_team

advertisement version: 2
Duplex: full
Power drawn: 15.400 Watts
Power request id: 48575, Power management id: 2
Power request levels are:15400 13000 0 0 0 
Management address(es): 
  IP address: 172.30.4.2

s1.chestersprings-lex.martin#'''


def cdp_neigh_detail(cdp):
  #import pprint from pprint
  h = "hostname s1-76037711"
  hname = h.split()
  hname = hname[1]
  #yields s1-76037711
  d = "ip domain-name nis.cdk.com"
  domain = d.split()
  domain = "." + domain[2]
  #yields nis.cdk.com,... you want to remove this from fully qualified to plain hostname
  mydict ={}
  counter = 0
  lines = cdp.splitlines()
  for line in lines:
      words = line.split(":")
      #pprint(words)
      
      if "Device ID" in words[0]:
          device = words[1]
          #print("I'm Printing the device now ,..", device)
          device = device.replace(domain, '')
          #print("CLEANED Device ID is,..", device)
      if '  IP address' in words[0]:
          ip = words[1]
          #print("I'm Printing the ip now ,..", ip)
      if 'Platform' in words[0]:
          platform = words[1]
          platform = platform.split(",")
          platform = platform[0]
          #print("I'm Printing the platform now ,..", platform)
      if 'Interface' in words[0]:
          lport = words[1]
          lport = lport.split(",")
          lport = lport[0]
          rport = words[2]
          counter = counter + 1
          itemname = "device" + str(counter)
          mydict[itemname] =  {"hostname": device,
                            "ipaddress": ip,
                            "platform": platform,
                            "local_port": lport,
                            "remote_port": rport,
                            }
  #print(mydict)
  for p_id, p_info in mydict.items():
    print("interface",p_info['local_port'])
    print("desc", p_info['hostname'] + p_info['platform'].replace("Cisco ",''), p_info['remote_port'].replace("GigabitEthernet", "G"), p_info['ipaddress'] + '\n')



cdp_neigh_detail(cdp)