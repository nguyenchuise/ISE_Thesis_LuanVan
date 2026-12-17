// Thương hiệu cá nhân cho intro: dùng lại cho mọi clip.
// Clip mới: chọn một preset (hoặc thêm preset), rồi render IntroH / IntroV với --props.
// Quy tắc bảo mật như Pha 1: không tên công ty, khách hàng, tool nội bộ hay số liệu kinh doanh.
import type {PersonalIntroProps} from './PersonalIntro';

const base = {
  src: 'intro/character.png', // public/intro/ — không đưa lên git (ảnh chân dung, repo public)
  nameLead: 'Chu Thái',
  nameAccent: 'Nguyên',
};

export const brandPresets = {
  // Mặc định: thông điệp xuyên suốt "AI không thay tư duy".
  slogan: {...base, tag: 'Systems Engineering × AI', tagline: 'Hiểu quy trình trước, để AI nâng tầm sau'},
  // Clip về nghề BA, phân tích yêu cầu, automation.
  ba: {...base, tag: 'Business Analyst · Automation & AI', tagline: 'Từ yêu cầu nghiệp vụ đến giải pháp chạy thật'},
  // Clip về đồ án, dữ liệu, mô hình.
  research: {...base, tag: 'Systems Engineering × AI', tagline: 'Từ bài toán quy trình đến mô hình kiểm chứng'},
  // Clip về sản xuất, chuỗi cung ứng, vận hành.
  operations: {...base, tag: 'Manufacturing & Supply Chain IT', tagline: 'Biến dữ liệu vận hành thành quyết định'},
} satisfies Record<string, PersonalIntroProps>;

export type BrandPreset = keyof typeof brandPresets;
export const defaultPreset: BrandPreset = 'slogan';
