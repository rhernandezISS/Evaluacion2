FROM ubuntu:22.04
RUN apt-get update &&         apt-get install -y --no-install-recommends apache2 &&         apt-get clean &&         rm -rf /var/lib/apt/lists/* /tmp/* /var/tmp/*
COPY index.html /var/www/html/
EXPOSE 80 
CMD ["apache2ctl", "-D", "FOREGROUND"]
