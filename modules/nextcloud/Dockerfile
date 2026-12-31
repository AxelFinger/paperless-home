FROM nextcloud:34.0.5-apache

# Native PHP SMB support avoids the size and performance limits of the CLI fallback.
RUN apt-get update \
    && apt-get install -y --no-install-recommends libsmbclient-dev pkg-config \
    && pecl install smbclient-1.2.0dev \
    && docker-php-ext-enable smbclient \
    && rm -rf /var/lib/apt/lists/* /tmp/pear
