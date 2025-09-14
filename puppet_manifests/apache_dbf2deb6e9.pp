# Puppet manifest to install and configure Apache web server
class apache_install {
  # Ensure the Apache package is installed
  package { 'apache2':
    ensure => installed,
  }

  # Ensure the Apache service is running and enabled at boot
  service { 'apache2':
    ensure     => running,
    enable     => true,
    hasrestart => true,
    hasstatus  => true,
    require    => Package['apache2'],
  }
}

# Apply the apache_install class
include apache_install