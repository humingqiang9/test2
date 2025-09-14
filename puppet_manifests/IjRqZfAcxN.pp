# Apache Installation Manifest
# This manifest ensures that Apache is installed, running, and properly configured

# Install the Apache package
package { 'httpd':
  ensure => installed,
}

# Ensure the Apache service is running and enabled at boot
service { 'httpd':
  ensure     => running,
  enable     => true,
  hasrestart => true,
  hasstatus  => true,
  require    => Package['httpd'],
}

# Manage the default virtual host configuration file
file { '/etc/httpd/conf.d/welcome.conf':
  ensure  => present,
  content => "# Default virtual host configuration\n<VirtualHost *:80>\n    DocumentRoot /var/www/html\n    ServerName localhost\n</VirtualHost>\n",
  require => Package['httpd'],
  notify  => Service['httpd'],
}