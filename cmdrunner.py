cmdrunner.py

import netmiko
import json

connection = netmiko.ConnectHandler(ip='206.88.19.56', device_type='cisco_ios', username='corcoras', password='F3nd3r0521')
cdp = connection.send_command('show cdp neigh det')
hostname = connection.send_command('show run | in hostname')
domain = connection.send_command('show run | in domain-name')
connection.disconnect()
devices = '''
206.88.19.54
206.88.19.55
206.88.19.59
206.88.19.60
206.88.19.61
206.88.19.62'''.strip().splitlines()

ip='206.88.19.56'
device_type='cisco_ios'
username='corcoras'
password='F3nd3r0521'
import netmiko
import json

def cmdrunner(ip='206.88.19.56', device_type='cisco_ios', username=username, password=password):
    connection = netmiko.ConnectHandler(ip, device_type, username, password)
    cdp = connection.send_command('show cdp neigh det')
    hostname = connection.send_command('show run | in hostname')
    domain = connection.send_command('show run | in domain-name')
    connection.disconnect()

cmdrunner(ip, username, password)


---------------- 
Microsoft Windows [Version 10.0.17134.2087]
(c) 2018 Microsoft Corporation. All rights reserved.

C:\Users\corcoras>pip install mac-vendor-lookup
Collecting mac-vendor-lookup
  Downloading https://files.pythonhosted.org/packages/79/4c/15028dab79ef245555db19ce0c681a5c449c3e020f6e6f842d135cd5938e/mac_vendor_lookup-0.1.11-py3-none-any.whl (316kB)
     |████████████████████████████████| 317kB 364kB/s
Collecting aiofiles (from mac-vendor-lookup)
  Downloading https://files.pythonhosted.org/packages/ba/21/df5eae4b6db2eb00d58428dd7f793ecbf99942fcafcea141cbf108fa72f4/aiofiles-0.6.0-py3-none-any.whl
Collecting aiohttp (from mac-vendor-lookup)
  Downloading https://files.pythonhosted.org/packages/85/8f/e4fb9574630ae3fe385549cd29174f57e2a0b6808b9109be9bdf6d5e8533/aiohttp-3.7.4.post0-cp36-cp36m-win_amd64.whl (630kB)
     |████████████████████████████████| 634kB 3.3MB/s
Requirement already satisfied: chardet<5.0,>=2.0 in c:\users\corcoras\appdata\local\programs\python\python36\lib\site-packages (from aiohttp->mac-vendor-lookup) (3.0.4)
Requirement already satisfied: attrs>=17.3.0 in c:\users\corcoras\appdata\local\programs\python\python36\lib\site-packages (from aiohttp->mac-vendor-lookup) (19.1.0)
Collecting yarl<2.0,>=1.0 (from aiohttp->mac-vendor-lookup)
  Downloading https://files.pythonhosted.org/packages/69/c9/eb6492cf3b1d41665aaf2350e611e44dcadf21c3fbdaaf1b8a28f60b00c9/yarl-1.6.3-cp36-cp36m-win_amd64.whl (124kB)
     |████████████████████████████████| 133kB 2.2MB/s
Collecting typing-extensions>=3.6.5 (from aiohttp->mac-vendor-lookup)
  Downloading https://files.pythonhosted.org/packages/60/7a/e881b5abb54db0e6e671ab088d079c57ce54e8a01a3ca443f561ccadb37e/typing_extensions-3.7.4.3-py3-none-any.whl
Collecting async-timeout<4.0,>=3.0 (from aiohttp->mac-vendor-lookup)
  Downloading https://files.pythonhosted.org/packages/e1/1e/5a4441be21b0726c4464f3f23c8b19628372f606755a9d2e46c187e65ec4/async_timeout-3.0.1-py3-none-any.whl
Collecting multidict<7.0,>=4.5 (from aiohttp->mac-vendor-lookup)
  Downloading https://files.pythonhosted.org/packages/ab/9f/9663fa1f11d29fc7b87ebc3c461735a04275392568f7a5dba40378d0f376/multidict-5.1.0-cp36-cp36m-win_amd64.whl (48kB)
     |████████████████████████████████| 51kB 812kB/s
Collecting idna-ssl>=1.0; python_version < "3.7" (from aiohttp->mac-vendor-lookup)
  Downloading https://files.pythonhosted.org/packages/46/03/07c4894aae38b0de52b52586b24bf189bb83e4ddabfe2e2c8f2419eec6f4/idna-ssl-1.1.0.tar.gz
Requirement already satisfied: idna>=2.0 in c:\users\corcoras\appdata\local\programs\python\python36\lib\site-packages (from yarl<2.0,>=1.0->aiohttp->mac-vendor-lookup) (2.7)
Installing collected packages: aiofiles, multidict, typing-extensions, yarl, async-timeout, idna-ssl, aiohttp, mac-vendor-lookup
  Running setup.py install for idna-ssl ... done
Successfully installed aiofiles-0.6.0 aiohttp-3.7.4.post0 async-timeout-3.0.1 idna-ssl-1.1.0 mac-vendor-lookup-0.1.11 multidict-5.1.0 typing-extensions-3.7.4.3 yarl-1.6.3
WARNING: You are using pip version 19.1, however version 21.1 is available.
You should consider upgrading via the 'python -m pip install --upgrade pip' command.

C:\Users\corcoras>python
Python 3.6.4 (v3.6.4:d48eceb, Dec 19 2017, 06:54:40) [MSC v.1900 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
>>> from mac_vendor_lookup import MacLookup
>>> print(MacLookup().lookup("40:b5:c1:8e:9f:d8")
... )
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "C:\Users\corcoras\AppData\Local\Programs\Python\Python36\lib\site-packages\mac_vendor_lookup.py", line 110, in lookup
    return self.loop.run_until_complete(self.async_lookup.lookup(mac))
  File "C:\Users\corcoras\AppData\Local\Programs\Python\Python36\lib\asyncio\base_events.py", line 467, in run_until_complete
    return future.result()
  File "C:\Users\corcoras\AppData\Local\Programs\Python\Python36\lib\site-packages\mac_vendor_lookup.py", line 94, in lookup
    return self.prefixes[mac[:6]].decode("utf8")
KeyError: b'40B5C1'
>>> print(MacLookup().lookup("40:b5:c1:8e:9f:d8"))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "C:\Users\corcoras\AppData\Local\Programs\Python\Python36\lib\site-packages\mac_vendor_lookup.py", line 110, in lookup
    return self.loop.run_until_complete(self.async_lookup.lookup(mac))
  File "C:\Users\corcoras\AppData\Local\Programs\Python\Python36\lib\asyncio\base_events.py", line 467, in run_until_complete
    return future.result()
  File "C:\Users\corcoras\AppData\Local\Programs\Python\Python36\lib\site-packages\mac_vendor_lookup.py", line 94, in lookup
    return self.prefixes[mac[:6]].decode("utf8")
KeyError: b'40B5C1'
>>> print(MacLookup().lookup("40:b5:c1:8e:9f:d8"))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "C:\Users\corcoras\AppData\Local\Programs\Python\Python36\lib\site-packages\mac_vendor_lookup.py", line 110, in lookup
    return self.loop.run_until_complete(self.async_lookup.lookup(mac))
  File "C:\Users\corcoras\AppData\Local\Programs\Python\Python36\lib\asyncio\base_events.py", line 467, in run_until_complete
    return future.result()
  File "C:\Users\corcoras\AppData\Local\Programs\Python\Python36\lib\site-packages\mac_vendor_lookup.py", line 94, in lookup
    return self.prefixes[mac[:6]].decode("utf8")
KeyError: b'40B5C1'
>>> mac = MacLookup()
>>> dir(mac)
['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'async_lookup', 'cache_path', 'find_vendors_list', 'get_last_updated', 'load_vendors', 'lookup', 'loop', 'sanitise', 'update_vendors']
>>> mac.update_vendors()
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "C:\Users\corcoras\AppData\Local\Programs\Python\Python36\lib\site-packages\mac_vendor_lookup.py", line 107, in update_vendors
    return self.loop.run_until_complete(self.async_lookup.update_vendors(url))
  File "C:\Users\corcoras\AppData\Local\Programs\Python\Python36\lib\asyncio\base_events.py", line 467, in run_until_complete
    return future.result()
  File "C:\Users\corcoras\AppData\Local\Programs\Python\Python36\lib\site-packages\mac_vendor_lookup.py", line 57, in update_vendors
    async with aiofiles.open(AsyncMacLookup.cache_path, mode='wb') as f:
  File "C:\Users\corcoras\AppData\Local\Programs\Python\Python36\lib\site-packages\aiofiles\base.py", line 75, in __aenter__
    self._obj = await self._coro
  File "C:\Users\corcoras\AppData\Local\Programs\Python\Python36\lib\site-packages\aiofiles\threadpool\__init__.py", line 80, in _open
    f = yield from loop.run_in_executor(executor, cb)
  File "C:\Users\corcoras\AppData\Local\Programs\Python\Python36\lib\concurrent\futures\thread.py", line 56, in run
    result = self.fn(*self.args, **self.kwargs)
FileNotFoundError: [Errno 2] No such file or directory: 'C:\\Users\\corcoras/.cache/mac-vendors.txt'
>>> def find_mac(mac_address):
...     print(mac.lookup(mac_address)
...
... )
...
>>> find_mac("f0:8e:db:84:7a:02")
VeloCloud Networks
>>> find_mac("00:10:49:3c:ad:ad")
ShoreTel, Inc
>>> find_mac("40:b5:c1:8e:9f:d8")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "<stdin>", line 2, in find_mac
  File "C:\Users\corcoras\AppData\Local\Programs\Python\Python36\lib\site-packages\mac_vendor_lookup.py", line 110, in lookup
    return self.loop.run_until_complete(self.async_lookup.lookup(mac))
  File "C:\Users\corcoras\AppData\Local\Programs\Python\Python36\lib\asyncio\base_events.py", line 467, in run_until_complete
    return future.result()
  File "C:\Users\corcoras\AppData\Local\Programs\Python\Python36\lib\site-packages\mac_vendor_lookup.py", line 94, in lookup
    return self.prefixes[mac[:6]].decode("utf8")
KeyError: b'40B5C1'
>>> find_mac("f0:8e:db:84:7a:02")
VeloCloud Networks
>>> find_mac("ac:7e:8a:db:e5:c1")
Cisco Systems, Inc




m ='''
s1-76037711#sho arp
Protocol  Address          Age (min)  Hardware Addr   Type   Interface
Internet  172.30.3.14             1   a851.5b3d.2c4c  ARPA   Vlan150
Internet  172.30.3.15             0   f248.a279.ec8f  ARPA   Vlan150
Internet  172.30.3.16             0   322a.cbca.3ed7  ARPA   Vlan150
Internet  172.30.3.17            90   66f1.96a7.2bf7  ARPA   Vlan150
Internet  172.30.3.19            15   f2dc.c977.7602  ARPA   Vlan150
Internet  172.30.3.20             0   4e65.bb97.1ad6  ARPA   Vlan150
Internet  172.30.3.21             1   c6af.93d5.4fb9  ARPA   Vlan150
Internet  172.30.3.28             1   40b8.9a57.0bd7  ARPA   Vlan150
Internet  172.30.3.31             0   f223.1783.8298  ARPA   Vlan150
Internet  172.30.3.32             0   02fa.a822.17d1  ARPA   Vlan150
Internet  172.30.3.37             0   ee1c.68d8.2c4c  ARPA   Vlan150
Internet  172.30.3.38             4   d495.2473.ffdc  ARPA   Vlan150
Internet  172.30.3.39             3   d495.2473.fb9f  ARPA   Vlan150
Internet  172.30.3.40             1   60f6.7721.5d27  ARPA   Vlan150
Internet  172.30.3.41             8   ccd9.ac6b.2015  ARPA   Vlan150
Internet  172.30.3.43             0   08e6.8984.3400  ARPA   Vlan150
Internet  172.30.3.44             0   5e09.9d2f.ec52  ARPA   Vlan150
Internet  172.30.3.45            38   f249.afd1.872f  ARPA   Vlan150
Internet  172.30.3.46             8   f227.1555.cf14  ARPA   Vlan150
Internet  172.30.3.47           189   8a78.513d.0149  ARPA   Vlan150
Internet  172.30.3.48            59   10f0.05c3.3aac  ARPA   Vlan150
Internet  172.30.3.49             0   d26d.1b48.d415  ARPA   Vlan150
Internet  172.30.3.50             1   d425.8bdc.ebcd  ARPA   Vlan150
Internet  172.30.3.51            61   4eb5.8216.4348  ARPA   Vlan150
Internet  172.30.3.52             1   6a01.51f8.c26f  ARPA   Vlan150
Internet  172.30.3.130          135   28cd.c443.b7ef  ARPA   Vlan150
Internet  172.30.3.135            0   Incomplete      ARPA   
Internet  172.30.3.137            5   985f.d357.03a8  ARPA   Vlan150
Internet  172.30.3.211            0   Incomplete      ARPA   
Internet  172.30.3.241            2   74da.380d.9aeb  ARPA   Vlan150
Internet  172.30.3.250            0   0018.0a0f.51e0  ARPA   Vlan150
Internet  172.30.3.254            -   40b5.c18e.9ffd  ARPA   Vlan150
Internet  192.168.53.1            0   4ce1.755d.4f64  ARPA   Vlan100
Internet  192.168.53.2            1   2c41.38ae.22e9  ARPA   Vlan100
Internet  192.168.53.8            2   e839.3550.b0bc  ARPA   Vlan100
Internet  192.168.53.16           0   24be.0524.9e43  ARPA   Vlan100
Internet  192.168.53.18         230   3cd9.2b6f.69e3  ARPA   Vlan100
Internet  192.168.53.22         221   80c1.6eef.76ce  ARPA   Vlan100
Internet  192.168.53.25          90   3cd9.2b74.6395  ARPA   Vlan100
Internet  192.168.53.27          31   80c1.6eef.7711  ARPA   Vlan100
Internet  192.168.53.31           1   80c1.6ef7.bc00  ARPA   Vlan100
Internet  192.168.53.32           9   e839.355b.b572  ARPA   Vlan100
Internet  192.168.53.35           0   e839.3543.aaee  ARPA   Vlan100
Internet  192.168.53.36           3   80c1.6eff.d6df  ARPA   Vlan100
Internet  192.168.53.40          48   082e.5f27.fb76  ARPA   Vlan100
Internet  192.168.53.42           6   6c3b.e518.f3de  ARPA   Vlan100
Internet  192.168.53.44           1   80c1.6ef5.2d2f  ARPA   Vlan100
Internet  192.168.53.46          22   b4b5.2fd0.9372  ARPA   Vlan100
Internet  192.168.53.49         132   80c1.6eff.7473  ARPA   Vlan100
Internet  192.168.53.50           0   80c1.6ee8.82ea  ARPA   Vlan100
Internet  192.168.53.52           5   0021.b7e7.99e4  ARPA   Vlan100
Internet  192.168.53.54         123   082e.5f06.a5a5  ARPA   Vlan100
Internet  192.168.53.57           4   082e.5f12.ebdc  ARPA   Vlan100
Internet  192.168.53.58          85   e839.355b.b4a7  ARPA   Vlan100
Internet  192.168.53.62           0   e839.355c.737c  ARPA   Vlan100
Internet  192.168.53.63         135   e839.3555.29dd  ARPA   Vlan100
Internet  192.168.53.67          22   e839.355d.a47f  ARPA   Vlan100
Internet  192.168.53.73         101   80c1.6eef.39c1  ARPA   Vlan100
Internet  192.168.53.74           0   80c1.6edf.300f  ARPA   Vlan100
Internet  192.168.53.75          46   0023.249e.7627  ARPA   Vlan100
Internet  192.168.53.77           3   e839.355c.140a  ARPA   Vlan100
Internet  192.168.53.80         132   0023.2487.c6a6  ARPA   Vlan100
Internet  192.168.53.87           6   80c1.6efc.425a  ARPA   Vlan100
Internet  192.168.53.89          28   0023.2485.accc  ARPA   Vlan100
Internet  192.168.53.90         135   0023.2487.c76c  ARPA   Vlan100
Internet  192.168.53.91           0   e839.355b.b487  ARPA   Vlan100
Internet  192.168.53.97          13   ac16.2d00.3c64  ARPA   Vlan100
Internet  192.168.53.111          5   0023.249e.7b29  ARPA   Vlan100
Internet  192.168.53.118          0   e839.355a.b972  ARPA   Vlan100
Internet  192.168.53.119         66   80c1.6ee5.1227  ARPA   Vlan100
Internet  192.168.53.123          0   2c27.d742.9c24  ARPA   Vlan100
Internet  192.168.53.134         40   e839.355c.3468  ARPA   Vlan100
Internet  192.168.53.136         18   3cd9.2b6f.6a58  ARPA   Vlan100
Internet  192.168.53.141        124   e839.3561.ca5b  ARPA   Vlan100
Internet  192.168.53.143          2   0023.2487.c77a  ARPA   Vlan100
Internet  192.168.53.144         13   e839.3559.d765  ARPA   Vlan100
Internet  192.168.53.146        143   2c41.389a.800e  ARPA   Vlan100
Internet  192.168.53.151          0   d495.24c2.4dea  ARPA   Vlan100
Internet  192.168.53.152        132   80c1.6efc.e415  ARPA   Vlan100
Internet  192.168.53.155          0   ec8e.b524.1252  ARPA   Vlan100
Internet  192.168.53.157          0   80c1.6ee8.8331  ARPA   Vlan100
Internet  192.168.53.158          2   80c1.6ee2.7daa  ARPA   Vlan100
Internet  192.168.53.163          1   00e0.db40.d644  ARPA   Vlan100
Internet  192.168.53.165          2   2c41.38ac.97bf  ARPA   Vlan100
Internet  192.168.53.167          0   80c1.6edf.305c  ARPA   Vlan100
Internet  192.168.53.170          1   ac16.2d00.1569  ARPA   Vlan100
Internet  192.168.53.172          2   0023.2487.c743  ARPA   Vlan100
Internet  192.168.53.176          0   80c1.6efe.db28  ARPA   Vlan100
Internet  192.168.53.178         14   80c1.6ee8.8332  ARPA   Vlan100
Internet  192.168.53.182        124   80c1.6eef.7712  ARPA   Vlan100
Internet  192.168.53.183         90   4ccc.6a10.f6b0  ARPA   Vlan100
Internet  192.168.53.187          0   2c41.3896.dfbb  ARPA   Vlan100
Internet  192.168.53.188        258   48df.3733.2e55  ARPA   Vlan100
Internet  192.168.53.191        111   480f.cf4c.c6df  ARPA   Vlan100
Internet  192.168.53.192          1   80c1.6edf.301e  ARPA   Vlan100
Internet  192.168.53.198          -   40b5.c18e.9fd1  ARPA   Vlan100
Internet  192.168.53.200          0   e839.3540.2ddb  ARPA   Vlan100
Internet  192.168.53.201          7   24be.0504.bd2c  ARPA   Vlan100
Internet  192.168.53.202          0   ecb1.d738.28f8  ARPA   Vlan100
Internet  192.168.53.215          1   001e.678a.dc71  ARPA   Vlan100
Internet  192.168.53.217        201   000a.cd33.5b4d  ARPA   Vlan100
Internet  192.168.53.227          0   80c1.6ef2.424f  ARPA   Vlan100
Internet  192.168.53.230          0   80c1.6edf.304f  ARPA   Vlan100
Internet  192.168.53.231          0   80c1.6ee5.1241  ARPA   Vlan100
Internet  192.168.53.241          0   ac16.2d78.1680  ARPA   Vlan100
Internet  192.168.53.247         17   48df.3733.2eb5  ARPA   Vlan100
Internet  192.168.53.248         29   d050.99c3.1abd  ARPA   Vlan100
Internet  192.168.53.249          0   0862.6682.a6e7  ARPA   Vlan100
Internet  192.168.53.253          0   0018.0a0f.51e0  ARPA   Vlan100
Internet  192.168.54.1           26   4ce1.755d.4f64  ARPA   Vlan200
Internet  192.168.54.10         252   0010.4939.54b0  ARPA   Vlan200
Internet  192.168.54.11         210   0010.4939.54e1  ARPA   Vlan200
Internet  192.168.54.12          27   0010.4939.5534  ARPA   Vlan200
Internet  192.168.54.13         112   0010.4939.54fe  ARPA   Vlan200
Internet  192.168.54.14          66   0010.4939.54bc  ARPA   Vlan200
Internet  192.168.54.15         230   0010.4939.549c  ARPA   Vlan200
Internet  192.168.54.16          14   0010.493b.fdaf  ARPA   Vlan200
Internet  192.168.54.17         225   0010.4939.54ef  ARPA   Vlan200
Internet  192.168.54.18         207   0010.4939.549b  ARPA   Vlan200
Internet  192.168.54.19         239   0010.4939.5498  ARPA   Vlan200
Internet  192.168.54.20         154   0010.4939.553f  ARPA   Vlan200
Internet  192.168.54.21           2   0010.4939.54f5  ARPA   Vlan200
Internet  192.168.54.23         246   0010.4939.552f  ARPA   Vlan200
Internet  192.168.54.24         187   0010.493b.fd1a  ARPA   Vlan200
Internet  192.168.54.25         156   0010.493b.fd1d  ARPA   Vlan200
Internet  192.168.54.27         219   0010.4939.553b  ARPA   Vlan200
Internet  192.168.54.28          92   0010.4939.54b6  ARPA   Vlan200
Internet  192.168.54.30          74   0010.4939.54f7  ARPA   Vlan200
Internet  192.168.54.31         227   0010.4939.5496  ARPA   Vlan200
Internet  192.168.54.33          40   0010.493b.fd21  ARPA   Vlan200
Internet  192.168.54.35         147   0010.493b.fd1f  ARPA   Vlan200
Internet  192.168.54.36         173   0010.493b.fd1e  ARPA   Vlan200
Internet  192.168.54.38         192   0010.4939.54ee  ARPA   Vlan200
Internet  192.168.54.39         166   0010.4939.5527  ARPA   Vlan200
Internet  192.168.54.40          54   0010.4939.550b  ARPA   Vlan200
Internet  192.168.54.45         200   0010.493b.fd83  ARPA   Vlan200
Internet  192.168.54.52         160   0010.4939.5491  ARPA   Vlan200
Internet  192.168.54.53          12   0010.493c.adad  ARPA   Vlan200
Internet  192.168.54.107         43   0010.493b.fd99  ARPA   Vlan200
Internet  192.168.54.110        118   0010.493b.fd26  ARPA   Vlan200
Internet  192.168.54.117          8   0010.4939.5543  ARPA   Vlan200
Internet  192.168.54.124         79   0010.4939.552d  ARPA   Vlan200
Internet  192.168.54.138         52   0010.4939.54fd  ARPA   Vlan200
Internet  192.168.54.199         94   0010.4939.553e  ARPA   Vlan200
Internet  192.168.54.221         19   0010.4918.8883  ARPA   Vlan200
Internet  192.168.54.247         12   0010.493c.ef2e  ARPA   Vlan200
Internet  192.168.54.248          1   0010.4931.ea79  ARPA   Vlan200
Internet  192.168.54.249          0   0010.493c.e890  ARPA   Vlan200
Internet  192.168.54.250          0   44a8.4205.e870  ARPA   Vlan200
Internet  192.168.54.253        139   0018.0a0f.51e0  ARPA   Vlan200
Internet  192.168.54.254          -   40b5.c18e.9fe2  ARPA   Vlan200
Internet  206.88.19.33            4   0017.c82b.4bb8  ARPA   Vlan75
Internet  206.88.19.34            1   0017.c844.6a64  ARPA   Vlan75
Internet  206.88.19.35            0   Incomplete      ARPA   
Internet  206.88.19.36            2   0017.c844.6a89  ARPA   Vlan75
Internet  206.88.19.37            6   0017.c844.6b47  ARPA   Vlan75
Internet  206.88.19.38            0   Incomplete      ARPA   
Internet  206.88.19.45            1   0017.c844.6a18  ARPA   Vlan75
Internet  206.88.19.46            0   0017.c844.6b48  ARPA   Vlan75
Internet  206.88.19.47           54   0017.c844.6a8c  ARPA   Vlan75
Internet  206.88.19.54          210   549f.c610.a4c1  ARPA   Vlan75
Internet  206.88.19.55          138   842a.fda8.5990  ARPA   Vlan75
Internet  206.88.19.59          214   ac7e.8adb.e5c1  ARPA   Vlan75
Internet  206.88.19.60          242   f08e.db84.7a02  ARPA   Vlan75
Internet  206.88.19.61            0   f08e.db84.7a02  ARPA   Vlan75
Internet  206.88.19.62            -   40b5.c18e.9fd8  ARPA   Vlan75
s1-76037711#'''.strip().splitlines()




import re
from mac_vendor_lookup import MacLookup
mac = MacLookup()
found_cisco = []
for line in m:
    line_2_list = line.split()
    if "nternet" in line:
        if "Incomplete" in line:
            pass
        else:
            if "75" in line:
                #print(line_2_list[3])
                c = line_2_list[3]
                c = c.replace(".", "")
                ip = line_2_list[1]
                #print(c)
                mac_2_colon = ':'.join(re.findall('..', c))
                #will look like this 00:17:c8:2b:4b:b8
                #print(mac_2_colon + " -->> " +  ip)
                #will look like this 00:17:c8:2b:4b:b8 -->> 206.88.19.33
                try:
                    #print(mac_2_colon)
                    dev = mac.lookup(mac_2_colon)
                    print(mac_2_colon + " " + dev + " -->> " +  ip)
                    if "Cisco" in dev:
                        print("found a cisco target,... " + ip)
                        #print(dev)
                        found_cisco.append(ip)
                        #makes a list found cisco targets 
                        #['205.190.130.123', '205.190.130.124', '205.190.130.125']
                except:
                    pass
                    print("could not lookup mac")