#define git 20240217
%define gitbranch release/24.02
%define gitbranchd %(echo %{gitbranch} |sed -e "s,/,-,g")
%define major 6
%define libname %mklibname KPim6PkPass
%define devname %mklibname KPim6PkPass -d

Name: 		kpkpass
Version:	26.08.1
%define is_beta %(if test `echo %{version} |cut -d. -f3` -ge 70; then echo -n 1; else echo -n 0; fi)
%if %{is_beta}
%define ftpdir unstable
%else
%define ftpdir stable
%endif
Release:	%{?git:0.%{git}.}1
%if 0%{?git:1}
Source0:	https://invent.kde.org/pim/kpkpass/-/archive/%{gitbranch}/kpkpass-%{gitbranchd}.tar.bz2#/kpkpass-%{git}.tar.bz2
%else
Source0: http://download.kde.org/%{ftpdir}/release-service/%{version}/src/kpkpass-%{version}.tar.xz
%endif
Summary:	Library for handling Apple Wallet pass files
URL: https://kde.org/
License: GPL
Group: System/Libraries
BuildRequires: cmake(ECM)
BuildRequires: cmake(Qt6)
BuildRequires: cmake(Qt6Core)
BuildRequires: cmake(Qt6DBus)
BuildRequires: cmake(Qt6Gui)
BuildRequires: cmake(Qt6Qml)
BuildRequires: cmake(Qt6Test)
BuildRequires: cmake(KF6Archive)
BuildRequires: shared-mime-info-devel
# For QCH format docs
BuildRequires: doxygen
BuildRequires: qt6-qttools-assistant

%rename plasma6-kpkpass

BuildSystem:	cmake
BuildOption:	-DBUILD_PYTHON_BINDINGS:BOOL=OFF
BuildOption:	-DKDE_INSTALL_USE_QT_SYS_PATHS:BOOL=ON

%description
Library for handling Apple Wallet pass files

%package -n %{libname}
Summary: Library for handling Apple Wallet pass files
Group: System/Libraries
Requires: %{name} >= %{EVRD}

%description -n %{libname}
Library for handling Apple Wallet pass files

%package -n %{devname}
Summary: Development files for %{name}
Group: Development/C
Requires: %{libname} = %{EVRD}

%description -n %{devname}
Development files (Headers etc.) for %{name}.

%files
%{_datadir}/qlogging-categories6/org_kde_kpkpass.categories
%{_datadir}/mime/packages/application-vnd-apple-pkpasses.xml

%files -n %{libname}
%{_libdir}/libKPim6PkPass.so*
%{_qtdir}/qml/org/kde/pkpass

%files -n %{devname}
%{_includedir}/KPim6/KPkPass
%{_libdir}/cmake/*
%{_qtdir}/metatypes/qt6kpim6pkpass_metatypes.json
