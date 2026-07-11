%global tl_name tkz-base
%global tl_revision 79618

Name:		texlive-%{tl_name}
Epoch:		1
Version:	4.21c
Release:	%{tl_revision}.1
Summary:	Tools for drawing with a cartesian coordinate system
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/tkz/tkz-base
License:	lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tkz-base.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tkz-base.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The bundle is a set of packages, designed to give mathematics teachers
(and students) easy access to programming of drawings with TikZ.

