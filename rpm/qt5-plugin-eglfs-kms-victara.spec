Name:       qt5-plugin-eglfs-kms-victara
Summary:    Qt 5 eglfs KMS integration for victara
Version:    5.6.3
Release:    1
License:    LGPLv2 with exception or LGPLv3
URL:        https://github.com/sailfishos/qtbase
Source0:    %{name}-%{version}.tar.bz2
BuildRequires:  pkgconfig(Qt5Core)
BuildRequires:  pkgconfig(Qt5Gui)
BuildRequires:  pkgconfig(Qt5DBus)
BuildRequires:  qt5-qtplatformsupport-devel >= 5.6.3
BuildRequires:  qt5-plugin-platform-eglfs >= 5.6.3
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(mtdev)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(freetype2)
Requires:   qt5-plugin-platform-eglfs >= 5.6.3

%description
The eglfs KMS device integration from qtbase, changed to turn the display
on together with the first new frame instead of showing the last old one.

%prep
%autosetup -n %{name}-%{version}

%build
export QTDIR=/usr/share/qt5
%qmake5
%make_build

%install
%qmake5_install

%files
%license LICENSE.LGPLv21 LICENSE.LGPLv3 LGPL_EXCEPTION.txt
%{_libdir}/qt5/plugins/egldeviceintegrations/libqeglfs-kms-victara-integration.so
