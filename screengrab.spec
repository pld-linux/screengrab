#
# Conditional build:
#
%define         qtver           6.6.0

Summary:	Crossplatform tool for fast making screenshots
Summary(pl.UTF-8):	Wieloplatformowe narzędzie do szybkiego tworzenia zrzutów ekranu
Name:		screengrab
Version:	3.2.0
Release:	1
License:	GPL-2.0-only
URL:		https://lxqt-project.org/
Source0:	https://github.com/lxqt/screengrab/archive/%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	056f634bf473d03a7975ef898822fd87
BuildRequires:	Qt6DBus-devel >= %{qtver}
BuildRequires:	Qt6Gui-devel >= %{qtver}
BuildRequires:	Qt6Network-devel >= %{qtver}
BuildRequires:	Qt6Svg-devel >= %{qtver}
BuildRequires:	Qt6WaylandClient-devel >= %{qtver}
BuildRequires:	Qt6Widgets-devel >= %{qtver}
BuildRequires:	Qt6Xml-devel >= %{qtver}
BuildRequires:	Vulkan-Loader-devel
BuildRequires:	cmake >= 3.18.0
BuildRequires:	fontconfig-devel
BuildRequires:	freetype-devel
BuildRequires:	kf6-kwindowsystem-devel >= 6.0.0
BuildRequires:	kp6-layer-shell-qt-devel >= 6.0.0
BuildRequires:	libglvnd-libGL-devel
BuildRequires:	libqtxdg-devel >= 4.4.0
BuildRequires:	libxcb-devel
BuildRequires:	lxqt-build-tools >= 2.4.0
BuildRequires:	perl-base
BuildRequires:	qt6-linguist >= %{qtver}
BuildRequires:	wayland-devel
BuildRequires:	wayland-egl-devel
BuildRequires:	xorg-lib-libX11-devel
BuildRequires:	xorg-lib-libXext-devel
BuildRequires:	xorg-lib-libxkbcommon-devel
Requires(post,postun):	gtk-update-icon-cache
Requires(post,postun):	hicolor-icon-theme
Requires:	hicolor-icon-theme

%description
An application for creating screenshots. ScreenGrab uses the Qt
framework and thus, it is independent from any desktop environment.

%description -l pl.UTF-8
Aplikacja do tworzenia zrzutów ekranu. ScreenGrab wykorzystuje
framework Qt, dzięki czemu jest niezależny od środowiska graficznego.

%post
%update_desktop_database_post
%update_icon_cache hicolor

%postun
%update_desktop_database_postun
%update_icon_cache hicolor

%prep
%setup -q

%build
%cmake -B build
%{__make} -C build

%install
rm -rf $RPM_BUILD_ROOT
%{__make} -C build install \
        DESTDIR=$RPM_BUILD_ROOT

%find_lang %{name} --with-qm

%files -f %{name}.lang
%defattr(644,root,root,755)
%doc AUTHORS CHANGELOG README.md
%attr(755,root,root) %{_bindir}/screengrab
%{_desktopdir}/screengrab.desktop
%{_iconsdir}/hicolor/scalable/apps/screengrab.svg
%{_datadir}/metainfo/screengrab.metainfo.xml
%dir %{_datadir}/screengrab
# required for the lang files
%dir %{_datadir}/screengrab/translations
%{_datadir}/screengrab/screengrab.conf

%clean
rm -rf $RPM_BUILD_ROOT
