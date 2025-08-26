
JSM_STATE_FILE = "state_iac_dev_vms_VMFUNCT_add_disk.json"

CUSTOM_FIELDS_TO_CREATE = [
    {
        "name": "env_vm_VMFUNCT_resource_add_disk_size_gb",
        "description": "La taille du disque à attacher à une VM",
        "type": "com.atlassian.jira.plugin.system.customfieldtypes:float",
        "searcherKey": "com.atlassian.jira.plugin.system.customfieldtypes:exactnumber",
        "defaultValue": 20
    },
    {
        "name": "env_vm_VMFUNCT_resource_add_disk_fs_type",
        "description": "Le type de file system du disque à attacher à une VM",
        "type": "com.atlassian.jira.plugin.system.customfieldtypes:select",
        "searcherKey": "com.atlassian.jira.plugin.system.customfieldtypes:multiselectsearcher",
        "options": [
            {"value": "NFS"},
            {"value": "XFS"},
            {"value": "ZFS"},
            {"value": "EXT4"},
            {"value": "EXT3"},
            {"value": "EXT2"},
            {"value": "BTRFS"},
        ],
        "defaultValue": "NFS",
    },
    {
        "name": "env_vm_VMFUNCT_resource_add_disk_mount_point",
        "description": "Le point de montage du disque à attacher à une VM",
        "type": "com.atlassian.jira.plugin.system.customfieldtypes:textfield",
        "searcherKey": "com.atlassian.jira.plugin.system.customfieldtypes:textsearcher",
        "defaultValue": "/mnt/data"
    },
]

