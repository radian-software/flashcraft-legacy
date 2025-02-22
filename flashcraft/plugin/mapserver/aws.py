import boto3

from flashcraft.pluginapi.common import PluginConfigSchema, PluginOptionString
from flashcraft.pluginapi.mapserver import MapserverPlugin


class MapserverPluginAWS(MapserverPlugin):
    def query_config_schema(self) -> PluginConfigSchema:
        return PluginConfigSchema(
            [
                PluginOptionString(
                    keyname="launch_template_name",
                    displayname="EC2 launch template name",
                    description="The name of an EC2 launch template that will be used to provision the EC2 instance. This is required, as it specifies most of the configuration for the EC2 instance, such as which VPC and subnets to use, tagging information, instance type, etc.",
                    required=True,
                ),
                PluginOptionString(
                    keyname="aws_access_key_id",
                    displayname="AWS access key ID",
                    description="The value of AWS_ACCESS_KEY_ID for an IAM user that has ec2:RunInstances and ec2:TerminateInstances permissions in your account.",
                    required=True,
                    sensitive=True,
                ),
                PluginOptionString(
                    keyname="aws_secret_access_key",
                    displayname="AWS access key secret",
                    description="The value of AWS_SECRET_ACCESS_KEY for an IAM user that has ec2:RunInstances and ec2:TerminateInstances permissions in your account.",
                    required=True,
                    sensitive=True,
                ),
                PluginOptionString(
                    keyname="install_dir",
                    displayname="FlashCraft installation directory",
                    description="The directory on the EC2 instance on which to install FlashCraft. This must be an absolute path.",
                    default="/opt/flashcraft",
                ),
                PluginOptionString(
                    keyname="install_script",
                    displayname="FlashCraft install script",
                    description="Shell snippet which can be used to install FlashCraft on your preferred instance. You can use any available environment variables; most relevant is are probably: ${FLASHCRAFT_VERSION} which is the version number of FlashCraft that is running the control server; and ${FLASHCRAFT_INSTALL_DIR} which is the configured installation directory. This script is only run if FlashCraft is not detected to be installed already. The current user will be root.",
                    default='pip3 install flashcraft==${FLASHCRAFT_VERSION} --prefix "${FLASHCRAFT_INSTALL_DIR}"',
                    multiline=True,
                ),
                PluginOptionString(
                    keyname="eip_allocation_id",
                    displayname="Elastic IP allocation ID",
                    description='If provided, the allocation ID of an existing Elastic IP in your AWS account that the provisioned EC2 instance will automatically associate when it starts up. This starts with "eip-". If not provided, the EC2 instance will have a random public IP address.',
                ),
            ]
        )
