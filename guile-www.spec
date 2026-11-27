%undefine	_debugsource_packages
Summary:	Guile WWW library
Summary(pl.UTF-8):	Biblioteka WWW do Guile
Name:		guile-www
Version:	2.42
Release:	1
License:	GPL
Group:		Development/Languages/Scheme
Source0:	https://download.savannah.gnu.org/releases/guile-www/%{name}-%{version}.tar.lz
# Source0-md5:	442542631cf8edd19dd2441fe8513de9
Patch0:		%{name}-option-ref.patch
URL:		https://www.gnu.org/software/guile-www/
BuildRequires:	guile-devel
BuildRequires:	lzip
Requires:	guile
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
This is the Guile WWW library, a set of Guile Scheme modules to
facilitate HTTP, URL and CGI programming.

%description -l pl.UTF-8
To jest biblioteka WWW dla Guile, czyli zestaw modułów Guile Scheme
mających za zadanie ułatwić programowanie HTTP, URL i CGI.

%prep
%setup -q
%patch -P0 -p1

%build
%configure
%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

rm $RPM_BUILD_ROOT%{_infodir}/dir

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p	/sbin/postshell
-/usr/sbin/fix-info-dir -c %{_infodir}

%postun	-p	/sbin/postshell
-/usr/sbin/fix-info-dir -c %{_infodir}

%files
%defattr(644,root,root,755)
%doc AUTHORS ChangeLog NEWS README
%{_datadir}/guile/site/www
%{_infodir}/*.info*
