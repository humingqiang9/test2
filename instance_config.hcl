variable "instance_type" {
  description = "The EC2 instance type to use for the server"
  type        = string
  default     = "t3.micro"
  
  validation {
    condition     = contains(["t3.micro", "t3.small", "t3.medium"], var.instance_type)
    error_message = "Instance type must be one of t3.micro, t3.small, or t3.medium."
  }
}