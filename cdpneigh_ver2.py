

def find_hostname(hostname):
    hname = hostname.split()
    hname = hname[1]
    return hname
    #yields s1-76037711

def find_domain_name(d = "ip domain-name wilkielexus.nis.cdk.com"):
    #d = "ip domain-name nis.cdk.com"
    domain = d.split()
    domain = "." + domain[2]
    return domain
    #yields nis.cdk.com,... you want to remove this from fully qualified to plain hostname

def cdp_neigh_detail(cdp):
  #import pprint from pprint
  '''h = "hostname s1-76037711"
  hname = h.split()
  hname = hname[1]'''
  hostname = "hostname s1-76037711"
  hname = find_hostname(hostname)
  #yields s1-76037711
  '''d = "ip domain-name nis.cdk.com"
  domain = d.split()
  domain = "." + domain[2]'''
  domain = find_domain_name()
  print(domain)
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
    print("desc", p_info['hostname'].replace(domain, '') + p_info['platform'].replace("Cisco ",''), p_info['remote_port'].replace("GigabitEthernet", "G"), p_info['ipaddress'] + '\n')



cdp_neigh_detail(cdp)