# Chef recipe to create a user
# Filename: 1MYNihImM7.rb

# Create a new user named 'myuser'
user 'myuser' do
  comment 'My Test User'
  uid 1001
  gid 1001
  home '/home/myuser'
  shell '/bin/bash'
  password '$1$xyz$wB0mC69BhgC6V45jKXLxd/'
  action :create
end

# Create the user's home directory
directory '/home/myuser' do
  owner 'myuser'
  group 'myuser'
  mode '0755'
  action :create
end