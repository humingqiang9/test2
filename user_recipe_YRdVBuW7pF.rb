# Chef recipe to create a user
# File name: user_recipe_YRdVBuW7pF.rb

# Create a new user named 'newuser'
user 'newuser' do
  comment 'New User'
  uid 1001
  gid 1001
  home '/home/newuser'
  shell '/bin/bash'
  password '$1$xyz$wC8hYHFjYQ0xMQpO04Sjh0' # Example encrypted password
  action :create
end

# Create home directory for the user
directory '/home/newuser' do
  owner 'newuser'
  group 'newuser'
  mode '0755'
  action :create
end