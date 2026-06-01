%global source_date_epoch_from_changelog 0

Name: wvinst
Version: v1.0
Summary: Installs Widevine DRM for chromium based browsers on Linux.
Release: 1
License: BSD-3-Clause
URL: https://github.com/alex-free/widevine-installer
Packager: Alex Free

%description
Installs Widevine DRM for chromium based browsers.

%install
mkdir -p %{buildroot}/usr/bin
cp %{_sourcedir}/wvinst %{buildroot}/usr/bin/

%files
/usr/bin/wvinst
