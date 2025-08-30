from scrapli.driver import GenericDriver

devices = [{
    "host": "10.213.111.21",
    "auth_username": "confbucket",
    "auth_password": "O2Qfd_Nv49",
    "auth_strict_key": False,
    "transport": "ssh2"
},
{
    "host": "10.150.20.90",
    "auth_username": "confbucket",
    "auth_password": "O2Qfd_Nv49",
    "auth_strict_key": False,
    "transport": "ssh2",
    "comms_prompt_pattern": r"^[a-z0-9.\-@()/:]{1,48}.*[#>$]\s*$"
}]

"""
questa regex
^[a-z0-9.\-@()/:]{1,48}.*[#>$]\s*$
matcha
confbucket@(LTM-Roma1)(cfg-sync Changes Pending)(Active)(/Common)(tmos)#

NOTE: è sufficiente trovare le regex che matchano il prompt per adattare
la funzione ad ogni apparato. è possibile modificare la regex facendo l'override
dell'opzione "comms_prompt_pattern" presente nel driver "GenericDriver"
"""



#for device in devices:
#    with GenericDriver(**device) as conn:
#        conn.send_command("terminal length 0")
#        response = conn.send_command("show run | i hostname")
#        responses = conn.send_commands(["show version", "show ip interface brief"])
#        print(response.result)
#        print("\n")
#        print(responses.result)
#        print("\n")

#with GenericDriver(**devices[0]) as conn:
#    conn.send_command("terminal length 0")
#    response = conn.send_command("show run")

with GenericDriver(**devices[1]) as conn:
    conn.send_command("modify cli preference pager disabled display-threshold 0")
    response = conn.send_command("show running-config")
